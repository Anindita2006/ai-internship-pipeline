---
name: resume-tailor
description: "Tailor a resume to a specific job/internship description and recommend Skills-field entries for job applications. Trigger whenever the user shares a job description or internship posting alongside (or after previously sharing) their resume/master profile and asks to tailor, customize, or optimize their resume for it, wants ATS-friendly keyword matching, wants to know what skills to list on an application, or asks what skills they're missing for a role. Also trigger on phrases like \"tailor my resume for this JD\", \"help me apply for this internship\", \"what skills should I put in the application\", \"am I missing anything for this role\". Output includes three parts: a tailored one-page resume as compilable LaTeX/Overleaf code, a Best/Optional skills list for the application form, and a gap analysis of what the JD wants that the user doesn't have. Truthfulness constraints in this skill are mandatory and override any instinct to make the candidate look stronger than the resume supports."
---

# Resume Tailor & Application Skills

Helps the user apply for a specific internship/job by producing a tailored resume
(as LaTeX/Overleaf code) and application-ready skills lists — without ever
fabricating experience.

## Non-negotiable rules (apply to every output in this skill)

1. **Never invent.** No skill, technology, project, employer, title, date, metric,
   certification, or responsibility may appear unless it is explicitly present in
   the user's master resume/profile as they gave it to you. If the JD wants
   something the user doesn't have, say so — do not paper over the gap.
2. **Preserve facts exactly.** Company names, project names, dates, degree names,
   GPA, titles — copied verbatim from the master resume, never altered to sound
   more relevant.
3. **Rewriting bullets is allowed; rewriting reality is not.** You may re-word,
   reorder, re-emphasize, and pull in JD-aligned terminology for phrasing that
   describes something the user actually did. You may not add a tool, outcome,
   scale, or metric that wasn't stated.
4. **When unsure whether something counts as "genuinely supported" by the resume,
   exclude it** and mention it in the gap analysis instead of guessing.
5. Truthfulness beats keyword-matching every time this creates tension.

## Required inputs

Before producing output, make sure you have both:
- **Master resume / profile**: the user's full resume, or a running profile of
  their experience, projects, skills, and education. If they've shared this
  earlier in the conversation or it's saved in memory, reuse it — don't ask
  again. If missing, ask for it.
- **Job/internship description**: the JD text or a link. If a link, fetch it.

If either is missing, ask for it before proceeding — don't guess at a JD's
requirements from a job title alone.

## Workflow

### Step 1 — Extract structured facts from the master resume
Pull out, verbatim: contact info, education (school, degree, dates, GPA),
experience (title, company, dates, location, bullets), projects (name, stack,
date, bullets), and a flat list of skills/tools the resume actually names.
Do not paraphrase this extraction — it's your source of truth for the rest of
the workflow, so keep it exact.

### Step 2 — Extract requirements from the JD
Pull out: required skills/tools, preferred (nice-to-have) skills, core
responsibilities, and any keywords/phrases that read like ATS filter terms
(e.g. specific languages, frameworks, methodologies, certifications).

### Step 3 — Match and rank
For each resume item (experience/project/skill), judge relevance to the JD.
Rank into tiers: clearly relevant, plausibly relevant, not relevant. Reword
bullets for anything relevant using the JD's own terminology where the user's
actual work supports it (e.g. if the JD says "RESTful APIs" and the resume
says "built backend endpoints," it's fine to say "RESTful APIs" — same fact in
ATS-friendly language; it is NOT fine to add "GraphQL" if the resume never
mentions it). Rewording must never upgrade what was actually done — if the
resume says the user debugged/maintained something, the tailored version must
still say debugged/maintained, never "built" or "developed."

**Filling the page:** target a well-balanced one-page resume, not the
sparsest one that technically fits. After placing all clearly-relevant
content, check remaining space. If there's meaningful whitespace left,
include genuinely real, plausibly-relevant content (a project or bullet that's
lower priority but still true and still useful context) to balance the page.
Never invent content or pad with filler, vague statements, or restated skills
just to consume space — every added line must be real information not yet
shown elsewhere. If everything relevant is already included and space
remains, leave the whitespace rather than pad.

**Section order:** keep the template's visual structure/formatting fixed —
don't redesign fonts, spacing, or section styling per job. Section *order*
can adapt: default order is Education, Skills, Projects, Experience,
Certifications/Achievements, but reorder sections when a different order
better foregrounds what's actually relevant to this JD (e.g. put Experience
before Projects if the JD is experience-heavy and the user has strong relevant
internship experience). Only reorder whole sections, not the general template
layout.

### Step 4 — Produce Output 1: Tailored Resume (LaTeX/Overleaf code)
Use `assets/template.tex` as the structural base (section commands, spacing,
one-page-safe margins — it's pre-tested to compile cleanly with plain
`pdflatex`, no exotic packages). Fill it with the ranked, reworded content from
Step 3, in the section order decided there. Rules:
- Keep it to one page. If content overflows even after cutting low-relevance
  additions, cut the least-relevant bullets/projects first — never shrink
  font/margins to the point of hurting readability, and never omit required
  sections (contact, education).
- Escape LaTeX special characters in user content: `& % $ # _ { } ~ ^ \`
- No professional-summary/objective section by default. Only add one if the
  specific job/application clearly benefits from it (e.g. the JD or
  application explicitly asks for one, or the user requests it).
  (e.g. "R&D" → `R\&D`, "50%" → `50\%`). This matters — unescaped characters
  break compilation in Overleaf.
- Deliver the LaTeX as a fenced ```latex code block the user can paste
  straight into a new Overleaf project (or as a `.tex` file via create_file if
  they ask for a downloadable file).
- Mention once, briefly, that they should paste it into a new Overleaf project
  and compile with pdfLaTeX. Don't over-explain LaTeX itself unless asked.

### Step 5 — Produce Output 2: Application Skills list
From the flat skills list built in Step 1, filtered against the JD:
- **Best skills to add** — skills genuinely on the resume AND explicitly
  relevant to the JD. Order by JD relevance.
- **Optional skills** — genuinely on the resume, relevant but lower priority
  (e.g. adjacent tools, general-purpose skills not emphasized in the JD).
- If the user mentions the application has a max skill count, cut from
  "Optional" first, then from the bottom of "Best."
- Never include a skill just because the JD mentions it — it must trace back
  to something in the master resume.

### Step 6 — Produce Output 3: Gap analysis
List JD requirements (required and preferred) that the resume does not
support. Be plain and specific — this is the most useful part of the output
for the user's own prep, so don't soften it into vagueness. Optionally, if
asked, suggest how they might quickly become genuinely able to claim one
(e.g. "a small weekend project would let you honestly add this").

## Output structure (default)

Respond with three clearly separated parts in this order: Tailored Resume
(LaTeX code), Application Skills (Best / Optional), Skills Gap. Keep prose
between them short — the lists and code carry the content.
