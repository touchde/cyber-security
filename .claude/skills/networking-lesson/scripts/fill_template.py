# Build a Networking for Security lesson (course 04; copied from backend-development's java-lesson skill) from a template, so that output in the book is never typed by hand:
#   python3 fill_template.py <examples dir> <outputs json> <destination> <template> [more templates...]
# Markers in a template (each closed with @@):
#   @@file LANG PATH@@        the whole file PATH (relative to examples/) as a ```LANG block
#   @@lines LANG PATH A-B@@   lines A to B of that file (for slides and excerpts; LANG may be javascript-library)
#   @@out KEY@@               what KEY printed in the run saved by capture_outputs.py: a ```text block for a program
#                             (05_args.mjs) and a ```console block for a session (05_args.session)
#   @@out KEY A-B@@           lines A to B of that output only (a SQL file, sql/03_select.sql, is a ```text block)
#   @@tx PATH@@ / @@tx PATH A-B@@  a terminal transcript saved beside the template (the container's first start), ```console
import json, pathlib, re, sys
ex, outs, dest = pathlib.Path(sys.argv[1]), json.loads(pathlib.Path(sys.argv[2]).read_text()), pathlib.Path(sys.argv[3])
src = "".join(pathlib.Path(p).read_text() for p in sys.argv[4:])
base = pathlib.Path(sys.argv[4]).parent
def fence(lang, text):
    # One backtick more than the longest run inside, so a README with its own code blocks stays one block.
    import re
    ticks = "`" * max([3] + [len(m) + 1 for m in re.findall(r"`{3,}", text)])
    return f"{ticks}{lang}\n{text.rstrip()}\n{ticks}"
def repl(m):
    kind, a, b, c = m.group(1), m.group(2), m.group(3), m.group(4)
    if kind == "out":
        if a not in outs: sys.exit(f"no output for {a!r}: run capture_outputs.py again, or check the key")
        lines = outs[a]
        if b and re.fullmatch(r"\d+-\d+", b):
            x, y = map(int, b.split("-")); lines = lines[x - 1:y]
        return fence("console" if a.endswith(".session") else "text", "\n".join(lines))
    if kind == "tx":
        lines = (base / a).read_text().rstrip("\n").splitlines()
        if b and re.fullmatch(r"\d+-\d+", b):
            x, y = map(int, b.split("-")); lines = lines[x - 1:y]
        return fence("console", "\n".join(lines))
    text = (ex / b).read_text()
    if kind == "lines":
        x, y = map(int, c.split("-")); text = "\n".join(text.splitlines()[x - 1:y])
    return fence(a, text)
book = re.sub(r"@@(file|lines|out|tx) (\S+)(?: (\S+))?(?: (\d+-\d+))?@@", repl, src)
left = re.findall(r"@@\w+ [^\n]*", book)
if left: sys.exit(f"markers left unfilled in {dest}: {left[:3]}")
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(book); print("wrote", dest, len(book.splitlines()), "lines")
