"""Check that a resume PDF can be read by ATS software.

Usage:
    python ats_check.py resume.pdf
    python ats_check.py resume.pdf --keywords keywords.txt --pages 1

keywords.txt has one job-description keyword per line.
Needs poppler (pdftotext, pdffonts) and: pip install pypdf
Exit code is 0 if every check passes, 1 if any fails.
"""
import argparse
import re
import subprocess
import sys
import unicodedata

from pypdf import PdfReader


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def normalise(text):
    # NFKC turns ligature characters such as "ﬁ" back into "fi"
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).lower()


def bad_characters(text):
    """Control or replacement characters mean a parser will see broken words."""
    return {c for c in text
            if c == "\ufffd" or (unicodedata.category(c) == "Cc" and c not in "\n\r\t\f")}


def font_problems(pdf):
    # pdffonts prints two header lines, then one line per font
    problems = []
    for line in run("pdffonts", pdf).splitlines()[2:]:
        name = line.split()[0]
        if "Type 3" in line:
            problems.append(f"{name} is a Type 3 (bitmap) font")
        # The last columns are: emb sub uni object-number generation
        elif line.split()[-5] != "yes":
            problems.append(f"{name} is not embedded")
    return problems


def has_keyword(keyword, text):
    # Lookarounds instead of \b, so that "C++" and "Node.js" match correctly
    return re.search(rf"(?<!\w){re.escape(normalise(keyword).strip())}(?!\w)", text) is not None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pdf")
    parser.add_argument("--keywords", help="text file, one keyword per line")
    parser.add_argument("--pages", type=int, default=1, help="expected page count")
    args = parser.parse_args()

    reader = PdfReader(args.pdf)
    by_poppler = run("pdftotext", "-layout", args.pdf, "-")
    by_pypdf = "\n".join(page.extract_text() or "" for page in reader.pages)
    text = normalise(by_poppler)

    results = []

    def check(name, ok, detail=""):
        results.append(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))

    check("Page count", len(reader.pages) == args.pages,
          f"{len(reader.pages)} (expected {args.pages})")

    fonts = font_problems(args.pdf)
    check("Fonts", not fonts, "; ".join(fonts))

    bad = bad_characters(by_poppler) | bad_characters(by_pypdf)
    check("No garbled characters", not bad, ", ".join(sorted(map(repr, bad))))

    # Two parsers should find nearly the same words
    a, b = (set(re.findall(r"\w{3,}", normalise(t))) for t in (by_poppler, by_pypdf))
    overlap = len(a & b) / max(len(a | b), 1)
    check("Two parsers agree", overlap >= 0.9, f"{overlap:.0%} of words match")

    check("Email found", re.search(r"[\w.+-]+@[\w-]+\.\w+", text) is not None)
    missing = [s for s in ("education", "skills", "projects") if s not in text]
    check("Main sections found", not missing, "missing " + ", ".join(missing) if missing else "")

    if args.keywords:
        with open(args.keywords, encoding="utf-8") as f:
            wanted = [line.strip() for line in f if line.strip()]
        absent = [k for k in wanted if not has_keyword(k, text)]
        score = (len(wanted) - len(absent)) / max(len(wanted), 1)
        # Information only: a low match is a gap to report, not a reason to add false skills
        print(f"[INFO] Keyword match: {score:.0%}" + (f", missing: {', '.join(absent)}" if absent else ""))

    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
