/** A small native form; all messages are Hungarian, even in an English browser. */
export {};
type Turnstile = {
  render: (target: HTMLElement, options: Record<string, unknown>) => string;
  reset: (id: string) => void;
};
declare global { interface Window { turnstile?: Turnstile } }

const form = document.querySelector<HTMLFormElement>('#feedback-form');
if (form) setup(form);

function setup(form: HTMLFormElement) {
  const status = document.querySelector<HTMLElement>('#feedback-status')!;
  const verificationStatus = document.querySelector<HTMLElement>('#verification-status')!;
  const retry = document.querySelector<HTMLButtonElement>('#verification-retry')!;
  const submit = document.querySelector<HTMLButtonElement>('#feedback-submit')!;
  const container = document.querySelector<HTMLElement>('#verification')!;
  let widget: string | undefined;
  let token = '';
  let waiting = false;
  let sending = false;
  let loading: Promise<void> | undefined;
  const control = (name: string) => form.elements.namedItem(name) as HTMLInputElement | HTMLTextAreaElement;
  const value = (name: string) => control(name).value.trim();
  const say = (message: string) => { status.textContent = message; status.focus(); };
  const clearErrors = () => {
    form.querySelectorAll('[aria-invalid]').forEach(el => el.removeAttribute('aria-invalid'));
    form.querySelectorAll<HTMLElement>('.field-error').forEach(el => { el.hidden = true; el.textContent = ''; });
  };
  const errors = (fields: Record<string, string>) => {
    for (const [name, message] of Object.entries(fields)) {
      const error = document.getElementById(`${name}-error`);
      const field = document.getElementById(name);
      if (error && field) { error.textContent = message; error.hidden = false; field.setAttribute('aria-invalid', 'true'); }
    }
    say('Ellenőrizd a megjelölt mezőket. A szöveged megmaradt.');
    const first = form.querySelector<HTMLElement>('[aria-invalid=true]');
    (first instanceof HTMLFieldSetElement ? first.querySelector('input') : first)?.focus();
  };
  const validate = () => {
    const fields: Record<string, string> = {};
    if (!value('suggestion')) fields.suggestion = 'Írd le, mit változtatnál, és miért.';
    if (value('email') && !/^[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+$/.test(value('email'))) fields.email = 'Adj meg egy érvényes e-mail-címet, vagy hagyd üresen a mezőt.';
    if (value('publication') === 'named' && !value('name')) fields.name = 'A névvel közléshez add meg a neved vagy az álneved.';
    if (!(control('privacyConsent') as HTMLInputElement).checked) fields.privacyConsent = 'A küldéshez szükség van az adatkezelési hozzájárulásodra.';
    if (Object.keys(fields).length) { errors(fields); return false; }
    return true;
  };
  const verificationFailed = (message: string) => {
    token = ''; waiting = false; submit.disabled = false;
    verificationStatus.textContent = message; retry.hidden = false;
  };
  async function loadVerification() {
    if (window.turnstile) return;
    if (!loading) loading = new Promise<void>((resolve, reject) => {
      const script = document.createElement('script');
      script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
      script.async = true;
      const timer = setTimeout(() => { script.remove(); reject(new Error('timeout')); }, 15000);
      script.onload = () => { clearTimeout(timer); window.turnstile ? resolve() : reject(new Error('unavailable')); };
      script.onerror = () => { clearTimeout(timer); script.remove(); reject(new Error('unavailable')); };
      document.head.append(script);
    }).catch(error => { loading = undefined; throw error; });
    await loading;
  }
  async function verify() {
    verificationStatus.textContent = 'A biztonsági ellenőrzés betöltése…';
    retry.hidden = true;
    try {
      await loadVerification();
      if (widget !== undefined) { window.turnstile!.reset(widget); return; }
      widget = window.turnstile!.render(container, {
        sitekey: form.dataset.sitekey, action: 'javaslat', language: 'hu', size: 'flexible',
        'response-field': false, 'feedback-enabled': false,
        callback: (freshToken: string) => {
          token = freshToken; verificationStatus.textContent = 'A biztonsági ellenőrzés sikerült.'; retry.hidden = true;
          if (waiting) { waiting = false; void send(); }
        },
        'error-callback': () => { verificationFailed('A biztonsági ellenőrzés nem sikerült. A szöveged megmaradt; próbáld újra.'); return true; },
        'expired-callback': () => verificationFailed('A biztonsági ellenőrzés lejárt. Indítsd újra.'),
        'timeout-callback': () => verificationFailed('A biztonsági ellenőrzés ideje lejárt. Indítsd újra.'),
        'unsupported-callback': () => verificationFailed('Ez a böngésző nem tudja elvégezni az ellenőrzést. Próbáld meg egy másik, friss böngészővel.'),
      });
    } catch { verificationFailed('A biztonsági ellenőrzés nem tölthető be. Ellenőrizd az internetkapcsolatot, majd próbáld újra.'); }
  }
  async function send() {
    if (sending) return;
    clearErrors();
    if (!validate()) { submit.disabled = false; return; }
    if (!token) { waiting = true; submit.disabled = true; await verify(); return; }
    sending = true; submit.disabled = true; submit.textContent = 'Küldés…';
    status.textContent = 'A javaslat küldése folyamatban van.';
    let accepted = false;
    try {
      const response = await fetch(form.action, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ article: value('article'), suggestion: value('suggestion'), replacement: value('replacement'), name: value('name'), email: value('email'), publication: value('publication'), privacyConsent: (control('privacyConsent') as HTMLInputElement).checked, website: control('website').value, turnstileToken: token }),
        signal: AbortSignal.timeout(25000),
      });
      const result = await response.json();
      if (response.ok && result.ok === true && typeof result.reference === 'string' && /^[0-9a-f-]{36}$/.test(result.reference)) {
        accepted = true;
        form.reset();
        say(`Köszönjük! A levelezőszolgáltatás átvette a javaslatodat továbbításra. Azonosító: ${result.reference}. Őrizd meg, ha később érdeklődnél vagy törlést kérnél. Ez még nem jelenti a javaslat elfogadását vagy nyilvános közlését.`);
      } else if (result.fields && typeof result.fields === 'object') errors(result.fields);
      else say(`${typeof result.message === 'string' ? result.message : 'A küldést nem sikerült megerősíteni.'} A szöveged megmaradt.`);
    } catch { say('A küldést nem sikerült megerősíteni. A szöveged megmaradt; őrizd meg, és próbáld újra később. Lehetséges, hogy az üzenet már elindult.'); }
    finally {
      sending = false; token = ''; submit.disabled = false; submit.textContent = 'Javaslat elküldése';
      if (widget !== undefined) window.turnstile?.reset(widget);
      if (accepted) verificationStatus.textContent = '';
    }
  }
  form.addEventListener('submit', event => { event.preventDefault(); if (!waiting) void send(); });
  retry.addEventListener('click', () => { if (sending) return; waiting = false; void verify(); });
  form.addEventListener('input', event => {
    const target = event.target as HTMLInputElement;
    target.removeAttribute('aria-invalid');
    const error = document.getElementById(`${target.id}-error`);
    if (error) { error.hidden = true; error.textContent = ''; }
  });
  const article = new URL(location.href).searchParams.get('cikk');
  if (article && /^(?:[1-9][0-9]?|10[01])$/.test(article)) control('article').value = `${article}. cikk`;
  form.hidden = false;
}
