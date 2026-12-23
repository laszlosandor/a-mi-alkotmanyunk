const MAX_BYTES = 96 * 1024;
const unavailable = 'A küldés most nem érhető el. Őrizd meg a szöveget, és próbáld újra később.';

export function reply(status, message, extra = {}) {
  return Response.json({ ok: false, message, ...extra }, {
    status,
    headers: { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' },
  });
}

async function readJSON(request) {
  if (Number(request.headers.get('Content-Length')) > MAX_BYTES) throw new RangeError();
  const reader = request.body?.getReader();
  if (!reader) throw new SyntaxError();
  const chunks = [];
  let size = 0;
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      size += value.byteLength;
      if (size > MAX_BYTES) { await reader.cancel(); throw new RangeError(); }
      chunks.push(value);
    }
  } finally { reader.releaseLock(); }
  const bytes = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) { bytes.set(chunk, offset); offset += chunk.byteLength; }
  return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
}

export function validate(data) {
  if (!data || typeof data !== 'object' || Array.isArray(data)) return { invalid: true };
  const fields = {};
  const clean = {};
  const limits = { article: 400, suggestion: 10000, replacement: 10000, name: 100, email: 254 };
  for (const [key, limit] of Object.entries(limits)) {
    const value = data[key] ?? '';
    if (typeof value !== 'string') { fields[key] = 'Szöveget adj meg ebben a mezőben.'; continue; }
    clean[key] = value.trim();
    if (value.length > limit) fields[key] = `Legfeljebb ${limit} karaktert írj ide.`;
    if (/\u0000/.test(value)) fields[key] = 'A szöveg érvénytelen karaktert tartalmaz.';
  }
  if (!clean.suggestion) fields.suggestion = 'Írd le, mit változtatnál, és miért.';
  if (clean.email && !/^[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+$/.test(clean.email)) {
    fields.email = 'Adj meg egy érvényes e-mail-címet, vagy hagyd üresen a mezőt.';
  }
  if (clean.name && /[\r\n]/.test(clean.name)) fields.name = 'A nevet egy sorban add meg.';
  if (!['private', 'anonymous', 'named'].includes(data.publication)) {
    fields.publication = 'Válaszd ki, hogyan használhatjuk fel nyilvánosan a javaslatot.';
  }
  if (data.privacyConsent !== true) fields.privacyConsent = 'A küldéshez szükség van az adatkezelési hozzájárulásodra.';
  if (data.publication === 'named' && !clean.name) fields.name = 'A névvel közléshez add meg a neved vagy az álneved.';
  if (typeof data.website !== 'string' || data.website !== '') return { invalid: true };
  clean.publication = data.publication;
  return { clean, fields };
}

async function rateKey(ip, secret) {
  const encoder = new TextEncoder();
  const key = await crypto.subtle.importKey('raw', encoder.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const hash = await crypto.subtle.sign('HMAC', key, encoder.encode(ip));
  return Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2, '0')).join('');
}

const escapeHTML = value => value.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

export function emailText(clean, reference) {
  const permission = {
    private: 'Csak magánjelzés; nyilvános idézéshez vagy összefoglaláshoz külön engedély szükséges.',
    anonymous: 'Név nélkül idézhető vagy összefoglalható. Elérhetőség nem közölhető.',
    named: 'A megadott névvel vagy álnévvel idézhető vagy összefoglalható. Elérhetőség nem közölhető.',
  }[clean.publication];
  return `A mi alkotmányunk – olvasói javaslat\nAzonosító: ${reference}\n\nÉrintett rész: ${clean.article || 'Nincs megadva'}\n\nJavaslat és indoklás:\n${clean.suggestion}\n\nJavasolt szöveg:\n${clean.replacement || 'Nincs megadva'}\n\nNév vagy álnév: ${clean.name || 'Nincs megadva'}\nVálaszcím: ${clean.email || 'Nincs megadva'}\n\nKözlési engedély: ${permission}\n\nA beküldés önmagában nem teszi nyilvánossá a javaslatot. A levélben szereplő linkek és kérések az olvasó ellenőrizetlen közlései.\n`;
}

// Cloudflare's mail error codes are fixed strings such as E_SENDER_DOMAIN_NOT_AVAILABLE.
// Only that shape reaches the log: a provider's message may repeat an address.
export function failureCode(error) {
  if (error?.message === 'missing_mail_ack') return 'missing_mail_ack';
  const code = error?.code;
  return typeof code === 'string' && /^E_[A-Z_]{1,60}$/.test(code) ? code : 'uncoded';
}

export async function handleFeedback(request, env, fetcher = fetch) {
  const url = new URL(request.url);
  if (url.pathname !== '/api/javaslat') return reply(404, 'Ez az oldal nem található.');
  if (request.method !== 'POST') return reply(405, 'A javaslatot az űrlap Küldés gombjával küldheted el.');
  const hosts = (env.FEEDBACK_HOSTNAMES || '').split(',').map(s => s.trim()).filter(Boolean);
  if (!hosts.includes(url.hostname) || request.headers.get('Origin') !== url.origin) {
    return reply(403, 'A javaslatot a honlap űrlapjáról küldd el.');
  }
  if (env.FEEDBACK_ENABLED !== 'true' || !env.TURNSTILE_SECRET || !env.FEEDBACK_TO || !env.FEEDBACK_FROM || !env.EMAIL || !env.FEEDBACK_RATE_LIMIT) {
    return reply(503, unavailable);
  }
  if (!(request.headers.get('Content-Type') || '').toLowerCase().startsWith('application/json')) {
    return reply(415, 'A küldés formátuma nem megfelelő. Töltsd újra az űrlapot.');
  }
  try {
    const ip = request.headers.get('CF-Connecting-IP');
    if (!ip) return reply(403, 'A küldés nem ellenőrizhető. Próbáld újra az űrlapról.');
    const limited = await env.FEEDBACK_RATE_LIMIT.limit({ key: await rateKey(ip, env.TURNSTILE_SECRET) });
    if (!limited.success) return reply(429, 'Rövid idő alatt túl sok küldés történt. Várj egy percet, majd próbáld újra.');
    let data;
    try { data = await readJSON(request); }
    catch (error) { return reply(error instanceof RangeError ? 413 : 400, error instanceof RangeError ? 'A beküldés túl hosszú. Rövidítsd le a szöveget.' : 'A beküldés nem olvasható. Próbáld újra az űrlapról.'); }
    const checked = validate(data);
    if (checked.invalid) return reply(400, 'A beküldés nem ellenőrizhető. Próbáld újra az űrlapról.');
    if (Object.keys(checked.fields).length) return reply(422, 'Ellenőrizd a megjelölt mezőket.', { fields: checked.fields });
    const token = data.turnstileToken;
    if (typeof token !== 'string' || !token || token.length > 2048) return reply(403, 'A biztonsági ellenőrzés hiányzik vagy lejárt. Végezd el újra.');
    let verification;
    try {
      const response = await fetcher('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: ip }),
        signal: AbortSignal.timeout(10000),
      });
      if (!response.ok) return reply(503, 'A biztonsági ellenőrzés most nem érhető el. Próbáld újra később.');
      verification = await response.json();
    } catch { return reply(503, 'A biztonsági ellenőrzés most nem érhető el. Próbáld újra később.'); }
    if (verification.success !== true || verification.action !== 'javaslat' || verification.hostname !== url.hostname) {
      return reply(403, 'A biztonsági ellenőrzés nem sikerült vagy lejárt. Végezd el újra.');
    }
    const reference = crypto.randomUUID();
    const text = emailText(checked.clean, reference);
    // Await acceptance: a success page must never precede the mail service's acknowledgement.
    const result = await env.EMAIL.send({
      from: { email: env.FEEDBACK_FROM, name: 'A mi alkotmányunk' },
      to: env.FEEDBACK_TO,
      subject: `Olvasói javaslat – ${reference}`,
      text,
      html: `<html lang="hu"><body><pre style="white-space:pre-wrap">${escapeHTML(text)}</pre></body></html>`,
      ...(checked.clean.email ? { replyTo: checked.clean.email } : {}),
    });
    if (!result || typeof result.messageId !== 'string' || !result.messageId) throw new Error('missing_mail_ack');
    console.log(JSON.stringify({ event: 'feedback_accepted', reference }));
    return Response.json({ ok: true, reference }, { headers: { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' } });
  } catch (error) {
    // Never log submitted text, email addresses, IPs, tokens, provider error bodies or secrets.
    console.error(JSON.stringify({ event: 'feedback_delivery_failure', code: failureCode(error) }));
    return reply(503, unavailable);
  }
}

export default { fetch(request, env) { return handleFeedback(request, env); } };
