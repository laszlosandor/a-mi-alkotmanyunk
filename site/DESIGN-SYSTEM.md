# Design system — A Mi Alkotmányunk

*The visual-language authority for the public site. ARCHITECTURE.md
says how the site is built; this file says how it looks, sounds, and
moves. Established 2026-06-11; iterate here, not in component code.*

---

## 1. Brand idea

**A közös szöveg** — the shared text. The product is a document that
belongs to everyone who reads it; the design's job is to make a
Markdown file feel like a civic object without costume. Three rules
fall out of this:

1. **Typography carries the dignity.** No illustration, no stock
   photography, no emoji, no gradient theatre. The text is the visual.
2. **Restraint signals competence.** One accent colour, hairline
   rules, generous whitespace, slow motion. Nothing blinks, nothing
   slides in from the side, nothing asks for attention before the
   reader does.
3. **The apparatus whispers.** Everything that is *about* the text
   (sources, cross-references, status, the English layer) renders
   smaller, lighter, and later than the text itself.

**Wordmark concept:** the lowercase phrase **a mi alkotmányunk** set in
the text serif, with **mi** carrying the brand treatment. Read it twice:
*our* constitution / *MI* (= AI in Hungarian) constitution. The pun is
there for those who see it and invisible to those who don't — which is
the right volume for it. No coat of arms, no tricolor band.

**The tricolor sheen (owner decision, 2026-07-03).** Green alone did not
conjure the Hungarian identity, so the **mi** letters — and only they —
carry a soft vertical wash of the flag: muted red into a narrow paper-
white glint into the brand green. Soft transitions, never three hard
bands; the green end is `--accent` itself, so the treatment resolves
into the existing accent system. This is the single sanctioned tricolor
appearance (wordmark, favicon, touch icon, OG card). Everywhere else
the "no tricolor decoration" rule stands. Fallback (no
`background-clip: text`): plain `--accent`, as before.

## 2. Colour

Political colour math, made explicit: orange is claimed (Fidesz), red
is claimed (the left, and the pre-1989 register), EU blue reads as
institutional Brussels. Deep green is the least-claimed band of the
tricolor — civic without costume — and it survives dark mode well.
The warm paper keeps the document-feel; pure white reads as app, not
text.

```css
:root {
  /* paper & ink */
  --paper:        #faf9f5;  /* warm off-white page */
  --paper-raised: #f3f1e9;  /* cards, rail background on mobile */
  --ink:          #1d2419;  /* green-black body text (≥7:1 on paper) */
  --ink-muted:    #5a6153;  /* apparatus, captions (≥4.5:1) */
  --rule:         #dcd9cd;  /* hairlines */

  /* accent */
  --accent:       #2f5233;  /* deep green: links, focus, the "mi" */
  --accent-ink:   #f5f7f2;  /* text on accent */
  --alert:        #7a3a1a;  /* umber; warnings only, rare */

  /* the tricolor sheen — ONLY for the "mi" mark (see §1) */
  --tri-red:      #b32c3b;  /* flag red, slightly muted */
  --tri-white:    #ece9dd;  /* pearl glint (paper-white vanishes on paper) */
  --tri-green:    var(--accent);
  /* gradient stops 0–50 / 54–56 / 60–100, calibrated to Literata's
     inline box: the lowercase bodies sit at ~39–74% of it */

  /* focus band (Tekercs) */
  --unfocused-opacity: 0.38;
}

@media (prefers-color-scheme: dark) {
  :root {
    --paper:        #161813;
    --paper-raised: #1d2019;
    --ink:          #e8e6dd;
    --ink-muted:    #9aa191;
    --rule:         #32362c;
    --accent:       #8fbf94;  /* lifted green for dark contrast */
    --accent-ink:   #10130e;
    --tri-red:      #d8515e;  /* lifted flag red */
    --tri-white:    #f0efe6;  /* softened glint (pure white glares) */
  }
}
```

Usage rules: body text is always `--ink` on `--paper`; the accent never
sets body text; `--alert` appears only for genuine warnings (e.g. a
stale-translation badge). Status badges use ink-muted outlines, not
fills.

## 3. Typography

- **Text face: Literata** (variable, optical sizes). Designed for
  long-form screen reading; complete Hungarian repertoire (ő ű Ő Ű)
  with correct double-acute design; free (OFL), self-hostable.
  Fallback stack: `"Literata", "Source Serif 4", Charter, Cambria,
  serif`.
- **UI face: Inter** (variable) for navigation, buttons, forms, the
  rail. Fallback: `"Inter", system-ui, sans-serif`.
- **Mono: JetBrains Mono** for file paths and the odd kbd; rare.

```css
:root {
  /* fluid modular scale, 1.2 ratio @320px → 1.25 @1280px */
  --step--1: clamp(0.83rem, 0.80rem + 0.15vw, 0.94rem); /* rail, captions */
  --step-0:  clamp(1.06rem, 1.00rem + 0.33vw, 1.25rem); /* body — 17→20px */
  --step-1:  clamp(1.28rem, 1.19rem + 0.45vw, 1.56rem); /* article titles */
  --step-2:  clamp(1.53rem, 1.39rem + 0.70vw, 1.95rem); /* part titles */
  --step-3:  clamp(1.84rem, 1.62rem + 1.10vw, 2.44rem); /* page titles */
  --step-4:  clamp(2.21rem, 1.87rem + 1.70vw, 3.05rem); /* the Preamble hero */

  --leading-text: 1.6;
  --leading-tight: 1.25;
  --measure: 38rem;          /* ~66ch at step-0; never exceed */
}
```

Conventions:

- Article headings use Literata semibold at `--step-1` and Hungarian
  sentence case. In the full reader, the article number sits halfway down
  the left margin of its article on wide screens. On narrow screens and in
  print the number runs into the title (`43. cikk — A sarkalatos törvények`).
  The accessible heading includes the number and title at every width.
- Paragraph numbers `(1) (2)` set as text, not list markers — they are
  part of the legal text and must be selectable/findable.
- The rail uses Inter at `--step--1`, `--ink-muted`, letter-spaced
  small caps **only** for the country codes (DE, PL).
- `font-size-adjust: from-font` normalises fallback metrics for the
  long-form text only. The sans UI chrome (buttons, spine, colophon,
  footer, pager) opts out (`none`): form controls never inherit it, so
  a link beside a button would otherwise render at a different size.
- Hungarian typographic details: „lower-upper” quotes, true em-dash
  with spaces for clause breaks, non-breaking space before the
  `%`-style postfixes where law requires; hyphenation on
  (`hyphens: auto; lang="hu"`) with `hyphenate-limit-chars: 6 3 2`.

## 4. Space, layout, surfaces

```css
:root {
  --space-1: 0.25rem; --space-2: 0.5rem; --space-3: 1rem;
  --space-4: 1.5rem;  --space-5: 2.5rem; --space-6: 4rem;
  --space-7: 6.5rem;  /* between articles in the Tekercs */
  --radius:  4px;     /* forms and chips only; text never sits in boxes */
}
```

- One column, centred, `max-inline-size: var(--measure)`; the rail
  hangs in the margin from ≥ 75rem viewports, folds under the article
  below that.
- Part dividers: Roman numeral + part title + a single `--rule`
  hairline; `--space-7` above and below. No background changes.
- Shadows: none. Elevation is expressed by `--paper-raised` + hairline.

## 5. Motion

| Token | Value | Use |
|---|---|---|
| `--ease-out` | `cubic-bezier(0.22, 1, 0.36, 1)` | everything that moves |
| `--dur-fast` | `150ms` | hover, focus ring |
| `--dur-med` | `300ms` | details/rail expansion |
| `--dur-slow` | `600ms` | view transitions between pages |

- **Kódex reader**: all text stays at full contrast. Scroll-spy updates
  the contents link only; it does not fade or move constitutional prose.
- **Comparison controls**: a per-article button changes body text only and
  says so. The top language link navigates the complete counterpart page.
- **Page navigation**: cross-document view transitions, fade-only.
- **Keyboard**: ←/→ page between articles in the reader (and along the
  pager on single pages); never intercepts typing or modifier chords.
- **`prefers-reduced-motion: reduce`**: scroll-linked animation off and
  every duration to `1ms`. Mandatory in every component. The page must
  be fully legible with all motion removed.

## 6. Components

| Component | Spec |
|---|---|
| **ArticleView** | `<article>` with legal text and anchor (`#cikk-43`); full contrast, hanging number; h3 under the full reader’s Part h2, h1 on standalone pages |
| **Colophon** | quiet wrapping line below the text: sources, outbound references, version labels, body-only comparison, permalink and clause-specific GitHub suggestion |
| **RefChip** | `→ 43` quiet pill, `--ink-muted` outline, hover = accent underline; links to `#cikk-43` |
| **StatusBadge** | outline chip: `hu-v2 · draft-v4`; turns `--alert` outline only when stale |
| **PartDivider** | Roman numeral + title + hairline; semantic h2 in full readers |
| **TocRail** | sticky left contents spine on desktop; an in-flow drawer on mobile, available inline without JavaScript; Escape closes and returns focus, selection focuses the article |
| **JavaslatButton** | primary action on article pages: accent outline (not fill), opens the pre-filled Issue Form |
| **PreambleHero** | landing: the Preamble set at `--step-4`/`--leading-tight`, no card, no image; ends in a quiet continue link into the full text (`Olvass tovább: 1. cikk →`) in pager grammar — muted sans, arrow, set to the inline-end side, never a boxed button; the method block below it opens with a hairline — the reader must see where the constitutional text ends and the site's own voice begins |
| **KeyNumbers** | the kozertheto table (199 képviselő, 2/3, 100 000 …) as a quiet definition list, never infographic styling |
| **Footer** | honesty line first (the *first public draft* is Claude Code's, the text evolves with proposals, changes are public on GitHub), then the licence line written as a plain sentence — what the reader may do, with the licence names as links; no social icons |

## 7. Voice and tone (site copy, not the constitutional text)

Follows `research/STYLE-HU.md` plus the kozerthetofogalmazas.hu
addendum (STYLE-HU §8): one idea per sentence, ≤ 20 words, active
voice, verbs over nominalisations, no "kerül"-passive, no
"amennyiben", front-load conditions, define jargon at first use.
Tone: meghívó, nem kioktató — invite, never lecture. The site never
claims authority ("ez Magyarország alkotmánya" is wrong); it offers a
draft ("ez egy tervezet — tedd jobbá").

## 8. Iconography & imagery

- Icons: none at launch except three line glyphs (search, language,
  external-link), stroke `--ink-muted`, 1.5px, from a single sprite.
- Imagery: none. The OG card is typographic: wordmark on `--paper`,
  accent "mi".
- Favicon: the accent-green "mi" ligature on transparent.

## 9. Do / don't

- **Do** let the text breathe; when in doubt, remove the element.
- **Do** keep every apparatus element findable (until-found, anchors).
- **Don't** use the tricolor as decoration — the sole exception is the
  sanctioned "mi" sheen (§1); no bands, borders, or backgrounds, ever.
- **Don't** animate anything the reader didn't cause (scroll counts as
  cause; arrival on the page does not).
- **Don't** introduce a second accent, a fill-style button, or a card
  shadow without amending this file first.

## September 2026 implementation alignment

Kódex supersedes the earlier Tekercs motion concept. Landing pages begin
with a short public-discussion-draft introduction and reading/feedback
links, followed by the prominent preamble. The serif, green/paper palette,
tricolor wordmark, and generous measure remain unchanged. Search uses
Pagefind Component UI with the same tokens and no modal. Interactive targets
have comfortable padding; coarse-pointer targets have a 3rem minimum height.
Site copy names the responsible editor and distinguishes machine-assisted
checks from independent review. Private feedback addresses are never shown.

## November 2026 alignment

The identity is unchanged: paper, deep green, Literata and Inter, the "mi"
wordmark. What changed is where things sit, so that rule 3 ("the apparatus
whispers") holds on every page.

- One shell: header (sidebar toggle, wordmark, search, one language link), a
  retractable sidebar (site pages, then contents by Part), and one footer.
- The full text carries only the text and one quiet "Részletek" link per
  article. The apparatus (models under "Lásd még", related articles, the
  "Szöveg: HU | EN" switch, suggestion buttons, version) is on the article page.
- No label above a page heading, no chains of mid-dot separated items, no
  arrows appended to link text. A list is a list; a sentence is a sentence.
- Article references are links in the text colour with a hairline underline;
  the accent appears on hover and focus. Where supported, a hint popover shows
  the target's title and opening words.
- The language of a body is switched with two-letter codes, not flags.

## December 2026 topbar & control refinement

- Shared `.btn` and `.textlang button` controls use `display: inline-flex; align-items: center; justify-content: center; line-height: 1` with `text-box: trim-both cap alphabetic` so `<button>` and `<a>` labels sit identically centered on iOS Safari and desktop browsers.
- On narrow viewports (`< 44rem`), the masthead wordmark occupies its own top line above a single aligned control bar (`Menü` left, `Keresés` and `English`/`Magyarul` right), with crisp `1.5px` stroke `currentColor` icons paired with visible labels.
- On coarse pointers (`@media (pointer: coarse)`), buttons keep compact visual proportions (`min-block-size: 2.2rem`) while expanding their touch target to ≥ 44px via an invisible `::after` hit area, avoiding oversized visible boxes.
- Voice and tone (§7) follows the relaxed `STYLE-HU.md` §8 rhythm guidance: cultivated, natural Hungarian prose rather than a mechanical 20-word cap.
