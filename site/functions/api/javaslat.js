// Only this endpoint invokes the private feedback Worker; reading stays static.
export async function onRequest({ request, env }) {
  if (request.method === 'POST' && env.FEEDBACK) {
    try { return await env.FEEDBACK.fetch(request); } catch { /* return a Hungarian failure below */ }
  }
  return Response.json({
    ok: false,
    message: 'A küldés most nem érhető el. Őrizd meg a szöveget, és próbáld újra később.',
  }, {
    status: request.method === 'POST' ? 503 : 405,
    headers: { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' },
  });
}
