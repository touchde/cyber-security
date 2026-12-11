"""Check a Networking for Security lesson: every ```console block in en/book.md must be lines of the
captured transcript (times, ports, sequence numbers, and ids read as placeholders), and the book must
name no private example file. The capture is the live proof that the commands ran; this checks that the
book shows only that captured output, which re-running a timing-sensitive lab cannot do reproducibly.
    python3 check.py 04-networking/sections/NN-lesson path/to/NN-lesson-out.json"""
import pathlib, re, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import lab

lesson = pathlib.Path(sys.argv[1]).resolve()
book = (lesson / "en/book.md").read_text()
runs = {name: lab.steady(lines) for name, lines in json.load(open(sys.argv[2])).items()}
errors = 0
for n, block in enumerate(re.findall(r"^```console\n(.*?)^```", book, re.S | re.M), 1):
    want = lab.steady(block.rstrip("\n").split("\n"))
    if not any(any(run[i:i + len(want)] == want for i in range(len(run) - len(want) + 1)) for run in runs.values()):
        errors += 1
        print(f"error  console block {n} is not in any captured session:\n   " + "\n   ".join(want[:6]))
for bad in sorted(set(re.findall(r"examples/|\.session\b", book))):
    errors += 1
    print(f"error  the book names a private file: {bad}")
if re.search(r"@@(file|lines|out)\b", book):
    errors += 1
    print("error  an unfilled @@ marker remains in the book")
print(f"{len(runs)} sessions, {errors} error(s)")
sys.exit(1 if errors else 0)
