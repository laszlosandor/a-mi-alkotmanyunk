/** Enable only after the private backend, Hungarian widget and delivery have
 * been verified. The destination address is never a public build variable. */
export const TURNSTILE_SITE_KEY = import.meta.env.PUBLIC_TURNSTILE_SITE_KEY?.trim() || '';
export const FEEDBACK_ENABLED = import.meta.env.PUBLIC_FEEDBACK_ENABLED === 'true';
if (FEEDBACK_ENABLED && !/^[a-zA-Z0-9_-]{20,100}$/.test(TURNSTILE_SITE_KEY)) {
  throw new Error('Enabled feedback requires a valid public Turnstile site key.');
}
export const FEEDBACK_FORM_URL = FEEDBACK_ENABLED ? '/javaslat/' : undefined;
