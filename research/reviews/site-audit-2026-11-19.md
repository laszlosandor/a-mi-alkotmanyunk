# Reading the discussion draft on the web

The audit covered the static reader in both languages, article details, the contents menu, search, public guides and the suggestion form. It used the Modern Web Guidance catalog available on 19 November 2026, the built output of the previous release and a clean Node 24 production build.

## Scope and findings

The catalog listed 209 guides. The CLI returned 191 full guides and withheld 18 that require an experimental browser opt-in. We screened the catalog by the features present on the site. The applicable areas included semantic headings and links, keyboard controls and focus, responsive layout and type, dark mode, disclosure and preview fallbacks, form validation, static search, loading priorities, caching, privacy and security. Guides for features such as authentication, payment, video, on-device AI, 3D and real-time analytics had no corresponding user journey.

| Reader task | Observation and change |
| --- | --- |
| Open the next article | Every HTML document carried the global CSS and reader script. The browser now caches their fingerprinted files across articles. On supported browsers a hover or comparable sign of intent can prefetch an article from its Details or adjacent-article link. The original links work independently. |
| Read Hungarian on a first visit | Article 3 fetched two full extended-Latin fonts to render the double acute. Three small regular/italic font subsets preserve the original four glyphs, advance widths and variation axes. Other extended letters can still use the original files. |
| Read a debate question | The question used the same font size as the answer and the answer opened with another bold question. Questions now use the next step up in the type scale, balanced wrapping and a tighter line height. The reader encounters each question once. |
| Find a peer or a Hungarian source | The methodology pages list all 26 peers in reading order. A four-column draft table overflowed on a 320px screen in English. Both pages now use an ordered list that forms two columns when space allows. Hungarian source labels name the earlier Constitution and the Fundamental Law in Hungarian. |
| Switch language, navigate or contribute | The article text switch, keyboard-operable menu and adjacent-page links were exercised. Searching for *méltóság* returned an article link. Submitting a blank local form identified invalid fields. Production email delivery was outside this reader test. |

## Measurements

On 19 November, a pair of live article requests returned HTTP 200 and `cf-cache-status: HIT` at the Los Angeles edge. Time to first byte was 370 ms with connection setup and 123 ms on the reused connection. The Worker configuration serves article paths directly from static assets and invokes the feedback code only for API requests. This sample cannot identify the latency experienced on a particular reader's connection.

A clean Chrome profile visiting Hungarian Article 3 loaded 407,012 bytes of font data before the change and 190,452 after it. Article 4's uncompressed HTML fell from 46,683 to 26,365 bytes. The next article reused the stylesheet with zero bytes transferred for CSS. External CSS introduces a stylesheet request on a cold visit. Asset byte counts and cache reuse are more reproducible here than a single local paint timing.

Chrome checks passed at 1440, 390 and 320 CSS pixels. The debate question and answer measured 24.96 and 20 px on desktop, 20.80 and 17.29 px at 390, and 20.48 and 17.06 px at 320. Checks included a single main heading, horizontal overflow on the tested routes, search, language switching, menu state and focus return, form validation and page runtime errors. Browser plugin unavailable for the local comparison; the measurements used Playwright with the installed Chrome. Real-user Core Web Vitals and a screen-reader study remain unmeasured.
