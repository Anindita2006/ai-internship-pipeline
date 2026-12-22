"""Flag anything in a tailored resume that the master resume does not contain.

Usage:
    python truth_check.py master.tex tailored.tex

It compares numbers and capitalised terms (tools, names, places). Anything
printed needs a human look: it may be invented, or just reworded.
Exit code is 0 if nothing is flagged, 1 otherwise.
"""
import re
import sys


def body(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = text.split(r"\begin{document}", 1)[-1]      # skip layout settings
    text = re.sub(r"(?<!\\)%.*", "", text)             # LaTeX comments
    text = re.sub(r"\\(vspace|hspace)\*?\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)        # commands, keeping their contents
    return re.sub(r"[\\{}$~|]", " ", text)


def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?[%+]?", text))


def terms(text):
    words = re.findall(r"[A-Za-z][\w+#.]*", text)
    return {w.rstrip(".") for w in words if any(c.isupper() for c in w)}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    master, tailored = body(sys.argv[1]), body(sys.argv[2])
    known = {w.rstrip(".").lower() for w in re.findall(r"[A-Za-z][\w+#.]*", master)}

    new_numbers = sorted(numbers(tailored) - numbers(master))
    new_terms = sorted(t for t in terms(tailored) if t.lower() not in known)

    print("Numbers not in master:", ", ".join(new_numbers) or "none")
    print("Terms not in master:  ", ", ".join(new_terms) or "none")
    sys.exit(1 if new_numbers or new_terms else 0)


if __name__ == "__main__":
    main()
