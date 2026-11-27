# Section 6: Processes and Services

> Covers chapter 6 in the [outline](../../../planning/outline.md).

## What You Will Learn

- What is running, with `ps` and `top`.
- Foreground, background, and jobs.
- Stopping a process with `kill` and signals.
- Services and `systemd`.
- Controlling services with `systemctl`.
- Finding what is listening on the machine.

## Before You Start

You need lesson 5 (users and permissions) and the idea of a **process** from How Computers Work (lesson 6): a running program, with a PID and a parent. This lesson is how you see and control processes and services on a real Linux system, which is the daily work of both keeping a server healthy and hunting for intruders. Output uses the `dara@ubuntu:~$` prompt; some commands need `sudo`.

---

## 1. What Is Running: ps and top

A running Linux system has many processes (How Computers Work, lesson 6). Two commands show them. **`ps`** gives a snapshot; the common form `ps aux` lists *every* process with useful columns:

```console
dara@ubuntu:~$ ps aux
USER     PID %CPU %MEM COMMAND
root       1  0.0  0.4 /sbin/init
root     412  0.0  0.3 /usr/sbin/sshd
dara    1876  0.1  0.6 /usr/bin/bash
dara    1990  0.0  0.2 ps aux
```

Read it with what you know (How Computers Work): **USER** (who owns the process), **PID** (its ID), **%CPU** / **%MEM** (resource use), and **COMMAND** (what it is). Notice PID 1 is `init` (the first process, the ancestor of all), and `sshd` runs as root.

**`top`** (or the friendlier **`htop`**, if installed) shows the same information **live and sorted by CPU use**, updating every second, like a task manager in the terminal (`q` to quit):

```console
dara@ubuntu:~$ top
  PID USER      %CPU %MEM COMMAND
 2314 dara      42.0  3.1 firefox
    1 root       0.0  0.4 systemd
```

These two commands are a defender's first move on any system (course 02's "explore a running system"). A SOC analyst or incident responder scans the process list for the abnormal: a process with a strange name, one owned by an unexpected user, one eating CPU for no reason, or an unusual parent (a web server spawning a shell). Malware is a process; finding it begins here.

## 2. Foreground, Background, and Jobs

When you run a command, it normally runs in the **foreground**: the shell waits for it to finish before giving you the prompt back. For a long-running command, you can send it to the **background** so you keep working, by adding **`&`**:

```console
dara@ubuntu:~$ sleep 300 &
[1] 4812
```

The `&` ran `sleep` in the background; the shell printed its **job number** `[1]` and its **PID** `4812`, and returned the prompt immediately. **`jobs`** lists what is running in the background of this shell:

```console
dara@ubuntu:~$ jobs
[1]+  Running    sleep 300 &
```

Other controls: **`Ctrl+Z`** pauses the foreground command and backgrounds it; **`bg`** resumes a paused job in the background; **`fg`** brings a background job back to the foreground. This matters in practice, you often start something long (a scan, a download) and background it, and in security you will see attackers try to run their programs in the background to keep them going. But a backgrounded job still ends when you close the shell; to keep a program running permanently, you use a **service** (topic 4).

## 3. Stopping a Process: kill and signals

To stop a process, you send it a **signal** with **`kill`**. Despite the name, `kill` sends *any* signal, not only "die"; a signal is a small message to a process. You give `kill` the PID:

```console
dara@ubuntu:~$ kill 4812
[1]+  Terminated  sleep 300
```

By default, `kill` sends the **TERM** (terminate) signal, a polite "please shut down", which lets the program clean up first. If a process ignores it and is stuck, **`kill -9`** sends the **KILL** signal, which force-stops it immediately, with no chance to clean up (use it only when the polite version fails). You need the right permissions: you can kill your own processes, but killing another user's or a system process needs `sudo` (permissions again, lesson 5).

Signals matter in security both ways. A defender uses `kill` to stop a malicious process once found. An attacker's malware may try to *ignore* termination signals to stay alive, or kill *your* security tools to blind you. And `kill` is tied to processes you identified with `ps`/`top`: the workflow is *find the bad process (ps/top) → stop it (kill)*, a core incident-response move.

## 4. Services and systemd

Most of what a server does runs not as a command you typed, but as a **service** (also called a **daemon**): a program that runs in the background, started automatically at boot, and kept running, a web server, the SSH server, a database. Services are how a machine does its job without anyone logged in.

On modern Linux (including Ubuntu), services are managed by **systemd**, the system and service manager. Recall from How Computers Work that **init is PID 1, the first process**; on these systems, that first process *is* systemd, and it starts and supervises all the services. So systemd is the parent of the running system: it launches services at boot (lesson 9's boot process ends here), restarts them if they crash, and controls their state.

Why this matters for security:

- **Services are the exposed surface.** A service like the SSH or web server listens for connections (topic 6), so it is what an attacker reaches first. Knowing your services means knowing your attack surface.
- **Persistence lives here.** Because systemd starts services at boot and keeps them running, attackers love to install themselves *as a service*, so their malware survives reboots and restarts automatically (the persistence idea from How Computers Work's boot lesson). Checking for unexpected services is a key investigation step.

## 5. Controlling Services: systemctl

You control services with **`systemctl`**. The pattern is `systemctl <action> <service>`. The common actions:

```console
dara@ubuntu:~$ systemctl status ssh
● ssh.service - OpenBSD Secure Shell server
     Loaded: loaded (/lib/systemd/system/ssh.service; enabled)
     Active: active (running) since Fri 2026-11-27 08:15:02; 2h ago
```

- **`status`** shows whether a service is running (`active`), and crucially whether it is **`enabled`** (set to start at boot) or `disabled`.
- **`start`** / **`stop`** turn a service on or off *now*.
- **`enable`** / **`disable`** set whether it starts *at boot*.
- **`restart`** stops and starts it (often needed after changing its config).

Changing services needs `sudo` (for example `sudo systemctl restart ssh`). Two distinctions to hold: **running vs enabled** (active right now vs set to auto-start), and that `systemctl list-units --type=service` lists all services. For security, `systemctl` is central to hardening (lesson 12): a core step is to **disable and stop services you do not need**, because every running service is attack surface. "If you are not using it, turn it off" is one of the simplest, most effective hardening rules, and `systemctl disable --now <service>` is how you do it.

## 6. What Is Listening on the Machine

A service only matters to an attacker if it is reachable over the network. The command **`ss`** ("socket statistics") shows what is **listening** for connections. The useful form is `ss -tlnp` (TCP, listening, numeric, with the program):

```console
dara@ubuntu:~$ sudo ss -tlnp
State   Local Address:Port   Process
LISTEN  0.0.0.0:22           sshd
LISTEN  0.0.0.0:80           nginx
LISTEN  127.0.0.1:3306       mysqld
```

Read it carefully, this is one of the most important security checks on any machine:

- **Port 22** is SSH, **80** is the web server, **3306** is MySQL (ports are explained in the Networking course). Each open port is a door.
- **`0.0.0.0`** means "listening on all network interfaces", reachable from *other machines* on the network. **`127.0.0.1`** means "localhost only", reachable only from this machine. That difference is huge: `mysqld` on `127.0.0.1` is far safer than on `0.0.0.0`.

This single command answers the key question "what can an attacker reach on this machine?" A hardening review runs `ss -tlnp` and asks of every listening port: *do we actually need this exposed?* An incident responder runs it to spot a **backdoor**, an unexpected port listening for the attacker's connections. Every listening service you do not need is risk; closing it (stop the service, topic 5) shrinks the attack surface.

You can now see and control what runs on a Linux system: list processes with `ps` and `top`, manage foreground and background jobs, stop processes with `kill`, control services with `systemctl`, and find what is listening with `ss`. Together these are the daily tools of keeping a system healthy and of hunting for an intruder. Next, we look at how software is installed and kept up to date: packages and updates.

---

## Common Mistakes

**1. Reaching for `kill -9` first.** The default `kill` (TERM) lets a program shut down cleanly. Use `-9` (KILL) only when the polite signal fails; it can leave things in a bad state.

**2. Confusing "running" with "enabled".** A service can be running now but not set to start at boot (or the reverse). `systemctl status` shows both; hardening needs both stopped *and* disabled.

**3. Ignoring who owns a process.** A process running as an unexpected user, or root when it shouldn't be, is a red flag. Read the USER column in `ps`.

**4. Leaving services running "just in case".** Every running, listening service is attack surface. If you do not use it, disable and stop it.

**5. Not checking what listens on `0.0.0.0`.** A service on all interfaces is reachable from the network; on `127.0.0.1` it is local only. `ss -tlnp` reveals the difference, check it.

## Summary

| Command | Does |
|---|---|
| `ps aux` | Snapshot of every process (USER, PID, %CPU, %MEM, COMMAND) |
| `top` / `htop` | Live, sorted process view (`q` quits) |
| `command &` / `jobs` / `fg` / `bg` | Run in background / list jobs / foreground / background |
| `kill PID` / `kill -9 PID` | Send TERM (polite) / KILL (force) to a process |
| systemd | The PID-1 service manager; starts and supervises services at boot |
| `systemctl status/start/stop/enable/disable` | Control a service now, and whether it starts at boot |
| `ss -tlnp` | What is **listening** for connections; `0.0.0.0` (network) vs `127.0.0.1` (local) |

## Check Your Understanding

1. What does `ps aux` show, and what are three things a defender looks for in the list?
2. What does adding `&` to a command do, and what happens to that job when you close the shell?
3. What is the difference between the default `kill` and `kill -9`, and when should you use `-9`?
4. What is a service (daemon), and what manages services on modern Ubuntu?
5. What is the difference between a service being "running" and being "enabled"?
6. In `ss -tlnp` output, what is the difference between a service listening on `0.0.0.0` and on `127.0.0.1`?
7. Why is disabling unused services a key hardening step?

**Answers**

1. A snapshot of every process, with its user, PID, CPU and memory use, and command. A defender looks for a strange/unexpected name, a process owned by an unexpected user (or root when it shouldn't be), one using lots of CPU for no reason, or an unusual parent.
2. It runs the command in the background, returning the prompt immediately. A backgrounded job ends when you close the shell (to keep something running permanently, use a service).
3. The default `kill` sends TERM, a polite request to shut down that lets the program clean up; `kill -9` sends KILL, which force-stops it immediately with no cleanup. Use `-9` only when the polite signal fails.
4. A service (daemon) is a background program started at boot and kept running (web server, SSH, database). On modern Ubuntu, systemd manages them (it is PID 1).
5. "Running" (active) means it is on right now; "enabled" means it is set to start automatically at boot. A service can be one without the other.
6. `0.0.0.0` means it listens on all interfaces, reachable from other machines on the network; `127.0.0.1` means localhost only, reachable only from this machine. The latter is far less exposed.
7. Because every running, listening service is attack surface, something an attacker can reach and try to exploit. Turning off what you don't use shrinks that surface.

## Practice

In your VM:

1. Run `ps aux | head` and read the columns. Find PID 1, what is it? Then run `top`, watch it for a few seconds, and press `q` to quit.
2. Run `sleep 120 &` to start a background job, then `jobs` to see it, then `kill <PID>` (use the PID it printed) to stop it. Confirm with `jobs` that it is gone.
3. Run `systemctl status ssh` (or another service). Is it active? Is it enabled? Then run `sudo ss -tlnp` and list which ports are listening and whether each is on `0.0.0.0` or `127.0.0.1`.

### A Worked Example

1. `ps aux | head` shows the header and the first processes; PID 1 is `systemd` (the init process, ancestor of all). `top` shows a live, CPU-sorted view; `q` exits.
2. `sleep 120 &` prints something like `[1] 4812`; `jobs` shows `[1]+ Running sleep 120 &`; `kill 4812` stops it and prints `Terminated`; `jobs` then shows nothing.
3. `systemctl status ssh` shows `active (running)` and `enabled` (starts at boot). `sudo ss -tlnp` might show `0.0.0.0:22 sshd` (SSH, reachable from the network) and `127.0.0.1:3306 mysqld` (MySQL, local only), so SSH is exposed to the network while MySQL is not.
