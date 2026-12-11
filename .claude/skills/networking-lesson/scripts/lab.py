"""The course 04 lab and its transcripts: shared by capture.py and check.py.

A .session file lists steps, one per line:
  net-1$ CMD      run CMD in that machine as dara (in /home/dara), shown as `dara@net-1:~$ CMD`
                  (machines: net-1, net-2, net-gw, kali); `mac$ CMD` runs on the Mac in the lab folder
                  (the lesson's examples copied to $EX), shown as `$ CMD`
  @net-1 CMD      the same, hidden (setup steps); `@mac CMD` too
  &net-1 CMD      start CMD in the background in that machine, hidden (a capture, a server)
  copy net-1 PATH copy examples/PATH into dara's home in that machine, hidden
  # ...           a comment
Every session starts from a fresh lab (compose down, then up), so runs repeat.
"""
import pathlib, re, shutil, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[4]
LAB = ROOT / "04-networking/lab"
MACHINES = {"net-1": "cs-net-1", "net-2": "cs-net-2", "net-gw": "cs-net-gw", "kali": "cs-net-kali"}
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")


def compose(*args, timeout=600):
    return subprocess.run(["docker", "compose", *args], cwd=LAB, capture_output=True, text=True, timeout=timeout)


def fresh_lab():
    compose("down", "--timeout", "1")
    done = compose("up", "-d", "--wait")
    if done.returncode:
        raise SystemExit("lab did not start:\n" + done.stderr[-2000:])


def run_in(machine, cmd, timeout=120, detach=False):
    if machine == "mac":
        raise ValueError
    args = ["docker", "exec", *(["-d"] if detach else []), "-u", "dara", "-w", "/home/dara",
            "-e", "LANG=C.UTF-8", "-e", "TERM=dumb", MACHINES[machine], "bash", "-c", cmd]
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout)


def clean(text):
    lines = [ANSI.sub("", l).rstrip() for l in text.replace("\r\n", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def run_session(path, examples):
    """Run one .session file in a fresh lab and return its transcript lines."""
    fresh_lab()
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "work"
        shutil.copytree(examples, work, ignore=shutil.ignore_patterns("*.session"))
        for n, raw in enumerate(path.read_text().splitlines(), 1):
            line = raw.rstrip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"^(@|&)?(net-1|net-2|net-gw|kali|mac)\$? (.*)$", line)
            if line.startswith("copy "):
                _, machine, rel = line.split(maxsplit=2)
                dest = "/home/dara/" + pathlib.PurePath(rel).name
                subprocess.run(["docker", "cp", str(work / rel), f"{MACHINES[machine]}:{dest}"], check=True,
                               capture_output=True)
                subprocess.run(["docker", "exec", MACHINES[machine], "chown", "dara:dara", dest], check=True)
                continue
            if not m:
                raise SystemExit(f"{path.name}:{n}: cannot read step: {line}")
            mark, machine, cmd = m.groups()
            if mark == "&":
                run_in(machine, cmd, detach=True)
                continue
            if machine == "mac":
                done = subprocess.run(["bash", "-c", cmd], cwd=LAB, capture_output=True, text=True, timeout=120,
                                      env={**__import__("os").environ, "EX": str(work)})
            else:
                done = run_in(machine, cmd)
            text = done.stdout + done.stderr
            if mark == "@":
                if done.returncode:
                    raise SystemExit(f"{path.name}:{n}: hidden step failed ({done.returncode}): {cmd}\n{text[-1500:]}")
                continue
            prompt = "$" if machine == "mac" else f"dara@{machine}:~$"
            out.append(f"{prompt} {cmd}")
            out += clean(text)
    return out


# Parts of a transcript that change on every run: compared as placeholders.
STEADY = [
    (r"@if\d+", "@if<n>"),
    (r"\bveth[0-9a-f]{7}\b", "veth<port>"),
    (r"rtt [a-z/]+ = .*", "rtt <stats>"),
    (r"\b\d+(\.\d+)? ?ms\b", "<t> ms"),
    (r"\btime \d+ms\b", "time <t>ms"),
    (r"(?<![\d.])(3[3-9]\d{3}|[45]\d{4}|60\d{3})(?![\d.])", "<port>"),
    (r"time=\S+", "time=<t>"),
    (r"\b\d\d:\d\d:\d\d\.\d{3,9}\b", "<clock>"),
    (r"\b(seq|ack|win|id|ttl remaining) \d+(:\d+)?", r"\1 <n>"),
    (r"(\d+\.\d+\.\d+\.\d+|[0-9a-f:]+)[.:](3[2-9]\d{3}|[4-6]\d{4})\b", r"\1.<port>"),
    (r"\bport (3[2-9]\d{3}|[4-6]\d{4})\b", "port <port>"),
    (r"TS val \d+ ecr \d+", "TS val <n> ecr <n>"),  # tcpdump TCP timestamps
    (r"(: )\d{2,5}([-+*])", r"\1<id>\2"),  # DNS transaction id in tcpdump
    (r"\(\d+\.\d+s latency\)", "(<t>s latency)"),  # nmap
    (r"  +", " "),  # collapse alignment padding (interface-index width varies per run)
    (r"\b\d+(\.\d+)? (seconds|secs?)\b", r"<t> \2"),
    (r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d\d [A-Z][a-z]{2} \d{4} \d\d:\d\d:\d\d \S+", "<date>"),
    (r"\b\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d(\.\d+)?Z?", "<date>"),
]


def steady(lines):
    out = []
    for line in lines:
        for pattern, repl in STEADY:
            line = re.sub(pattern, repl, line)
        out.append(line)
    return out
