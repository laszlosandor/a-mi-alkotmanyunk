# Elena assessment — 2026-09-15

**Decision: keep the current Astro templates and native reader controls.**
Elena is compatible with the site's progressive enhancement approach, but
the existing controls do not yet benefit enough from its reactive component
model to justify adding a runtime dependency. Revisit for a concrete
interactive feature, rather than replacing the static reader as a whole.

## What was assessed

The official site and npm registry identify `@elenajs/core` 1.0.1. The project
is MIT licensed, has no runtime dependencies, and targets reusable component
libraries and design systems. Its published compressed core size is 2.9 KB.
These are upstream statements, not a measurement of an Elena implementation
in this site. [Introduction](https://elenajs.com/)

Composite components enhance existing light-DOM HTML, which fits Astro's
server-generated, readable Markdown output. They would let us preserve native
buttons, links, headings, and the text available without JavaScript. Elena's
own documentation distinguishes this design philosophy from the library
itself. [Component models](https://elenajs.com/components/overview)

Its lifecycle adds property/attribute synchronization, batched reactive
updates, and component setup/cleanup. We inspected the core implementation
as well as the lifecycle documentation; library-managed cleanup does not
remove the need to manage custom listeners and observers we add ourselves.
[Lifecycle](https://elenajs.com/components/lifecycle),
[core source](https://github.com/arielsalminen/elena/blob/main/packages/core/src/elena.js)

## Fit to this site

| Surface | Current need | Decision |
| --- | --- | --- |
| Article body comparison | Toggle existing body visibility and its native button label | Keep the small existing handler; no rendering or reactive data model needed. |
| Mobile contents | Open/close navigation, manage Escape and focus | Keep native navigation and button semantics with the existing handler. |
| Current article indicator | Observe scrolling through static text | Keep IntersectionObserver; Elena would not replace this logic. |
| Search | Load language-specific index and accessible search UI | Pagefind already supplies its component UI. Another wrapper adds no demonstrated benefit. |
| Suggestions | GitHub links and a native Hungarian form, disabled pending provider verification | Native form controls and a small validation/submission module suffice; no account system or reusable reactive component is needed. |

The built homepage's complete reader script is approximately 2.3 KB minified,
1.1 KB gzip at this revision, excluding search-only Pagefind. Elena's core
alone would exceed that existing code before adding our component behavior.
This comparison is a reason to demand a maintenance benefit, not a claim that
Elena is a large framework or that transfer size is the only consideration.

The site performs full document navigation. It does not currently remount a
shared widget across frameworks or synchronize a complex set of reactive
properties. Those are the areas where Elena would do more useful work.

## Conditions for adoption

A future clause-comparison workspace or reusable review widget is a plausible
pilot. Keep Astro for content, routing and static output; introduce one
composite component only when it measurably simplifies state or lifecycle
management. Preserve the server-rendered text and native interactive elements.

Before shipping that pilot:

- Measure the compiled page bundle and compare implementation complexity.
- Exercise keyboard focus, language changes, failed/delayed scripts and no-JS
  content in the same reader journeys used for the current site.
- Check actual supported browsers. Upstream tests the latest two releases;
  its documented minimum versions do not certify our CSS or component behavior.
- Keep ordinary class-based CSS unless newer features have an appropriate
  fallback. Upstream documents browser-specific `@scope` issues and incomplete
  scoped-registry support. Validate user-provided URLs separately from template
  escaping. [Known issues](https://elenajs.com/advanced/gotchas)

Version 1.0.1, a public implementation, documentation and a test suite provide
something concrete to evaluate. They do not establish long-term maintenance
or this project's accessibility. No Elena dependency, MCP service or secondary
bundler was installed for this assessment; no benefit requires one today.

**17 September follow-up:** replacing the proposed hosted fallback with the
native form does not change this decision. The form has local validation and
an asynchronous submission state, but no shared reactive data model. Revisit
Elena if those controls become a reusable family of components; the present
implementation does not establish a maintenance benefit from a migration.
