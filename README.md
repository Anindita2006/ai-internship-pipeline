# AI Internship Pipeline

An AI workflow that finds internships, tailors my resume to each one and drafts outreach emails. It runs every day on a schedule, and nothing is sent until I say yes.

I built it for my own internship search, using Claude scheduled tasks, a custom Claude Skill, Google Drive, Google Sheets and Gmail.

## How it works

```mermaid
flowchart LR
    A[Daily schedule] --> B[Search job boards]
    B --> C[Remove duplicates, scams and unpaid roles]
    C --> D[Score fit]
    D --> E[Tailor resume and draft emails]
    E --> F[Truth and ATS checks]
    F --> G{I approve?}
    G -- yes --> H[Submit or send, then log in tracker]
    G -- no --> I[Skip]
```

## Design choices

- **A human decides.** Every application and email needs a yes for that specific item.
- **No invented experience.** Each resume is compared with one master resume, and anything not in it is removed.
- **ATS checks are run, not assumed.** Every PDF is read by two parsers before use.
- **Careful outreach.** Only published email addresses, a few emails a day, and a limit on follow-ups.
- **It knows when to stop.** Logins, CAPTCHAs, fees and sites that don't allow automation are handed back to me.

## What's in this repo

| Folder | Contents |
|---|---|
| `prompts/` | The evening and morning task prompts, shortened and with personal details removed |
| `skill/resume-tailor/` | The Claude Skill that tailors a LaTeX resume |
| `scripts/` | Standalone versions of the ATS and truth checks |
| `templates/` | Empty tracker, watchlist, outreach log and answer bank |
| `examples/` | A made-up resume and keyword list to try the scripts on |

## Try the checks

You need Python and [poppler](https://poppler.freedesktop.org) (`apt install poppler-utils` or `brew install poppler`).

```bash
pip install -r scripts/requirements.txt
python scripts/ats_check.py examples/sample_resume.pdf --keywords examples/keywords.txt
python scripts/truth_check.py examples/sample_resume.tex examples/sample_resume.tex
```

The ATS check looks at page count, fonts, garbled characters, reading by two parsers and keyword match. It caught a real bug in my own resume: bitmap fonts made "Office" read as "Oce".

## Limitations

- The workflow runs inside Claude, so this repo has the prompts, skill and checks, not a standalone app.
- The truth check compares words and numbers. It can't tell when a sentence is exaggerated, so a person still has to read it.
- Job boards change often, so searches can miss listings.

Built with Claude and Claude Code.
