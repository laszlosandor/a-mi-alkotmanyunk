# CLAUDE.md

@AGENTS.md

## Claude Code specifics

- Project facts live in `AGENTS.md` (shared with Codex); edit them there,
  not here. Use the claude-md-management plugin to keep both files lean.
- **Site work:** run the modern-web-guidance skill before any HTML/CSS/
  client-side change; use frontend-design for visual direction within
  `site/DESIGN-SYSTEM.md`; use the Cloudflare plugin (Wrangler, since `site/`
  has `wrangler.jsonc`) for Workers and deployment checks.
- **Reviewing the official procedural proposal or legal wording:** use the
  legal plugin skills (e.g. legal-risk-assessment, compliance-check) and the
  Legal Data Hunter connector for peer texts; their output is support for the
  owner's judgment, not legal advice or certification.
- **Browser checks:** Safari MCP needs `full_page: true` screenshots; verify
  the pathname after navigating.
