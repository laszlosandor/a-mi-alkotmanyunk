// Worker entry for the site on Workers static assets. Every request is served
// from the built files except /api/*, which runs here first: the proposal form
// posts to /api/javaslat, and this forwards it to the private feedback Worker
// through a service binding. Reading and search stay fully static.
// (functions/api/javaslat.js is the same logic for the Pages deployment and can
// be deleted once the domain is served by this Worker.)
const UNAVAILABLE = 'A küldés most nem érhető el. Őrizd meg a szöveget, és próbáld újra később.';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/javaslat' || url.pathname === '/api/javaslat/') {
      if (request.method === 'POST' && env.FEEDBACK) {
        const forwarded = url.pathname === '/api/javaslat'
          ? request
          : new Request(new URL('/api/javaslat', url), request);
        try { return await env.FEEDBACK.fetch(forwarded); } catch { /* answer in Hungarian below */ }
      }
      return Response.json({ ok: false, message: UNAVAILABLE }, {
        status: request.method === 'POST' ? 503 : 405,
        headers: { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
