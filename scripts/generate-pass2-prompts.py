"""Generate the 16 pass-2 research session prompts."""
from pathlib import Path

OUT = Path("/Users/laszlosandor/Documents/GitHub/hungarian-constitution/prompts/research/pass-2")
OUT.mkdir(parents=True, exist_ok=True)

# (number, slug, first-pass file(s) list, SKELETON articles, codebook section pointer)
TOPICS = [
    (1, "preamble-and-state-identity",
     ["preamble-and-state-identity.md"],
     "Preamble, 1, 2, 4, 5",
     "Basic Principles, State Definition and Symbols (codebook §General Characteristics)"),
    (2, "fundamental-rights-and-freedoms",
     ["fundamental-rights-and-freedoms.md"],
     "5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 30, 31, 33, 34, 35, 84",
     "Rights → Civil and Political; Rights → Rule of Law Principles; Rights → Information; Rights → Religion; Criminal Procedures"),
    (3, "social-and-economic-rights",
     ["social-and-economic-rights.md"],
     "18, 19, 25, 26, 27, 28, 29, 30, 31, 32",
     "Rights → Economic Rights; Rights → Social and Family; Special Issue Domains → Environment"),
    (4, "structure-of-government-separation-of-powers",
     ["structure-of-government-separation-of-powers.md"],
     "1, 2, 3, 37, 42a, 45, 47, 49, 50, 52, 59",
     "Basic Principles; Constitutional Form and Structure"),
    (5, "the-legislature",
     ["the-legislature.md"],
     "37, 38, 39, 40, 41, 42, 42a, 43, 44, 45, 46",
     "Legislature → Form and Structure; Legislature → Powers; Oversight Powers; Legislation; Special Legislation; Rules and Restrictions"),
    (6, "the-executive",
     ["the-executive.md", "art11-government-pm.md", "government-pm-t2.md"],
     "11, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 86",
     "Executive → Head of State; Executive → Head of Government; Executive → Cabinet; Executive → Structure; Special Issue Domains → Military"),
    (7, "the-judiciary-and-constitutional-court",
     ["the-judiciary-and-constitutional-court.md"],
     "3, 20, 51, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 89",
     "Judiciary → Form and Structure; Supreme Court; Ordinary Court; Administrative; Constitutional Court; Judicial Review; Removal; Membership"),
    (8, "local-government",
     ["local-government.md"],
     "70, 71, 72, 73",
     "Federalism → General Structure; Federalism → Autonomy of Indigenous Groups (negative — confirm absence); local-government variables"),
    (9, "elections-and-referenda",
     ["elections-and-referenda.md"],
     "22, 38, 74, 75, 76, 77",
     "Elections (codebook section); Citizens → suffrage; referendum-related variables"),
    (10, "emergency-powers",
     ["emergency-powers.md"],
     "87, 88, 89, 90",
     "Rules and Restrictions → emergency provisions; Special Issue Domains → Military"),
    (11, "amendment-procedures",
     ["amendment-procedures.md"],
     "95, 96",
     "Constitutional Form and Structure → amendment procedure; eternity/unamendable provisions"),
    (12, "eu-integration-and-international-law",
     ["eu-integration-and-international-law.md"],
     "44, 91, 92, 93, 94",
     "General Characteristics → international law treatment; treaty ratification; supranational integration variables"),
    (13, "public-finances-and-fiscal-rules",
     ["public-finances-and-fiscal-rules.md"],
     "43, 73, 78, 79, 80, 81, 82",
     "Criminal Procedures → Debt; budget and central-bank related variables; State audit body"),
    (14, "ombudsman-and-oversight-bodies",
     ["ombudsman-and-oversight-bodies.md"],
     "12, 23, 41, 75, 81, 82, 83, 84, 85, 89",
     "Independent agencies/commissions; ombudsman variables; central bank; data protection; media/communications"),
    (15, "transitional-provisions",
     ["transitional-provisions.md"],
     "97, 98, 99, 100",
     "General Characteristics → transitional provisions (`tranprov` variable family); entry-into-force and repeal patterns"),
    (16, "misc-provisions",
     ["misc-provisions.md"],
     "4, 6, 33, 34, 35, 36, 58, 64, 85, 86",
     "Rights → Citizenship; Special Issue Domains → Media and Communications; State Definition and Symbols; Special Issue Domains → Military"),
]

TPL = """# Pass-2 research session {nn} — {slug}

## Session name
constitution-research-pass2-{nn:02d}-{slug}

## Resume command
  claude --resume constitution-research-pass2-{nn:02d}-{slug}

---

## Task

Run the pass-2 quantitative complement for topic {nn:02d} — **{display_slug}**.

Produce `research/topics/{slug}-pass2.md` following the procedure in
`prompts/research/pass-2/_TEMPLATE.md`. Read that template before
starting; the per-topic parameters below fill in the slots it leaves
open.

---

## Topic-specific parameters

### First-pass file(s) to read

{first_pass_files}

### SKELETON articles tagged with this topic (scope of §4 design check)

{skeleton_articles}

Open `research/SKELETON.md` and locate every one of these articles.
For each: extract the YAML metadata block (`primary_sources`,
`hungarian_baseline`, `cross_refs_out`, `cross_refs_in`) and the summary
paragraph. These are the design choices §4 of the output will check.

### Codebook entry points

Start in `data/characteristics/codebook_v5.pdf` at these section(s):

{codebook_pointer}

Use the codebook TOC (pp. 1–4) to expand into sub-sections as needed.
Record every variable you actually use in §1 of the output with its
page reference and value scheme.

### Output

- Primary file: `research/topics/{slug}-pass2.md`
- Appended findings: `research/HANDOFF.md`
- Commit: `research: pass-2 quantitative complement for {slug}`

### Subagents

Useful subagents:
- One per CCP variable to compute the prevalence and cross-tabs in
  parallel.
- One to scan the chronology for that variable's flip history.
- A synthesis subagent to write §4 (SKELETON design check) once §2 and
  §3 are complete.

### Discipline reminders (from `_TEMPLATE.md`, condensed)

- No internet calls. Local CCP + first-pass topic file are sufficient.
- No edits to SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or
  article files. Surface, do not decide.
- Quote codebook variable names verbatim.
- Cite cells, not impressions. Every §4 / §5 claim points to a §2 / §3
  number.
- Hostile-witness rule: surface outliers and flip-flops even when the
  topic file or DECISIONS make the case for keeping them. Let the
  human reader weigh.

End by printing: "Pass-2 research {nn:02d} complete: {slug}"
"""

for nn, slug, fps, articles, codebook in TOPICS:
    display_slug = slug.replace("-", " ").title().replace("And", "and").replace("Of", "of")
    fp_lines = "\n".join(f"- `research/topics/{f}`" for f in fps)
    art_lines = f"Articles **{articles}** — from `research/SKELETON.md`."
    content = TPL.format(
        nn=nn,
        slug=slug,
        display_slug=display_slug,
        first_pass_files=fp_lines,
        skeleton_articles=art_lines,
        codebook_pointer=codebook,
    )
    out = OUT / f"session-pass2-{nn:02d}-{slug}.txt"
    out.write_text(content, encoding="utf-8")
    print(f"wrote {out.name} ({len(content)} bytes)")

print(f"\nDone. {len(TOPICS)} pass-2 session prompts written to {OUT}")
