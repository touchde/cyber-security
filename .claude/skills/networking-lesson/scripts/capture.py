"""Run a lesson's .session files in the lab and save every transcript as JSON for fill_template.py:
    python3 capture.py <examples dir> <out.json> [session names...]"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import lab

examples, dest = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2])
only = set(sys.argv[3:])
outs = json.loads(dest.read_text()) if dest.exists() and only else {}
for session in sorted(examples.glob("*.session")):
    if only and session.name not in only:
        continue
    outs[session.name] = lab.run_session(session, examples)
    print(f"ok   {session.name}: {len(outs[session.name])} lines")
dest.write_text(json.dumps(outs, indent=1, ensure_ascii=False))
print("wrote", dest)
