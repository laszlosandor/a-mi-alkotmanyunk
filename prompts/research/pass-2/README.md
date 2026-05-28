# Second-pass research — quantitative complement

The first-pass research (`prompts/research/pass-1/`) built the 20 topic
files under `research/topics/` by extracting verbatim text from priority
constitutions on the Constitute Project. That covered the top-26 EU
sources plus selected non-EU democracies.

The **second pass** extends coverage to **all 193 in-force constitutions**
using the local CCP datasets that now live under `data/`. Per `research/PLAN.md`
§12, each second-pass session produces a quantitative complement at
`research/topics/<topic>-pass2.md` that:

- Tests `research/SKELETON.md` design choices against the full universe.
- Detects contentious flip-flops via the chronology data.
- Surfaces omissions — provisions widely adopted by high-ranked peers
  but missing from the SKELETON.

Pass-2 surfaces; humans decide. **Pass-2 sessions do not edit SKELETON,
STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or any article file.** They
write `research/topics/<topic>-pass2.md`, append flagged items to
`research/HANDOFF.md`, and stop.

## The 16 sessions

| # | Slug | First-pass file | SKELETON articles |
|---:|---|---|---|
| 01 | preamble-and-state-identity | `topics/preamble-and-state-identity.md` | Preamble, 1, 2, 4, 5 |
| 02 | fundamental-rights-and-freedoms | `topics/fundamental-rights-and-freedoms.md` | 5–24, 30, 31, 33–35, 84 |
| 03 | social-and-economic-rights | `topics/social-and-economic-rights.md` | 18, 19, 25–32 |
| 04 | structure-of-government-separation-of-powers | `topics/structure-of-government-separation-of-powers.md` | 1, 2, 3, 37, 42a, 45, 47, 49, 50, 52, 59 |
| 05 | the-legislature | `topics/the-legislature.md` | 37–46, 42a |
| 06 | the-executive | `topics/the-executive.md` + `topics/art11-government-pm.md` + `topics/government-pm-t2.md` | 11, 45–58, 86 |
| 07 | the-judiciary-and-constitutional-court | `topics/the-judiciary-and-constitutional-court.md` | 3, 20, 51, 59–69, 89 |
| 08 | local-government | `topics/local-government.md` | 70–73 |
| 09 | elections-and-referenda | `topics/elections-and-referenda.md` | 22, 38, 74–77 |
| 10 | emergency-powers | `topics/emergency-powers.md` | 87–90 |
| 11 | amendment-procedures | `topics/amendment-procedures.md` | 95, 96 |
| 12 | eu-integration-and-international-law | `topics/eu-integration-and-international-law.md` | 44, 91–94 |
| 13 | public-finances-and-fiscal-rules | `topics/public-finances-and-fiscal-rules.md` | 43, 73, 78–82 |
| 14 | ombudsman-and-oversight-bodies | `topics/ombudsman-and-oversight-bodies.md` | 12, 23, 41, 75, 81, 82, 83, 84, 85, 89 |
| 15 | transitional-provisions | `topics/transitional-provisions.md` | 97–100 |
| 16 | misc-provisions | `topics/misc-provisions.md` | 4, 6, 33–36, 58, 64, 85, 86 |

(Topic 16 is named *misc-provisions* in `topics/` and *misc* in
first-pass session file `session-16-misc.txt`. The topic file is
authoritative.)

## Running the batch

All 16 sessions are independent and may run in parallel. The user has
prepared the batch to use **Opus 4.7 at max thinking effort**. See
`RUNNER.md` in this folder for the invocation script.

Recommended order if running serially: 11 → 10 → 04 → 07 → 06 → 05 →
09 → 01 → 02 → 03 → 12 → 13 → 14 → 08 → 16 → 15. This puts the
high-impact-on-SKELETON topics first so that any flagged edits surface
early.

## Methodology template

Every session follows `_TEMPLATE.md` in this folder. The per-topic
session files are short — they just fill in the topic-specific
parameters. Read `_TEMPLATE.md` if you are designing additional
sessions or auditing the output format.

## Expected outputs

Per session:
- `research/topics/<topic>-pass2.md` (new file)
- Appended findings in `research/HANDOFF.md`
- A commit with message `research: pass-2 quantitative complement for <topic>`

After all 16 complete, the reconciliation pass (manual) consolidates
flagged items into a single batch of human decisions.
