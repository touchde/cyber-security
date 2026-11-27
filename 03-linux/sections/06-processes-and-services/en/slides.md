---
title: "Linux for Security — Section 6: Processes and Services"
videos:
  1: Seeing and Stopping Processes
  2: Services, systemd, and What Is Listening
---

<!-- 1.1 -->
<!-- layout: title -->

# Processes and Services

## Video 1 · Seeing and Stopping Processes

Linux for Security · Section 6

In this video, you will learn:

- What is running: `ps` and `top`
- Foreground, background, and jobs
- Stopping a process: `kill` and signals

---

<!-- 1.2 -->

# What is running: ps and top

```console
dara@ubuntu:~$ ps aux
USER     PID %CPU %MEM COMMAND
root       1  0.0  0.4 /sbin/init
root     412  0.0  0.3 /usr/sbin/sshd
dara    1876  0.1  0.6 /usr/bin/bash
```

- **`ps aux`**: a snapshot of every process (USER, PID, %CPU/%MEM, COMMAND).
- **`top`** / **`htop`**: the same, **live and sorted by CPU** (`q` quits).

**A defender's first move:** scan for a strange name, an unexpected user, odd CPU, a weird parent. Malware is a process, finding it starts here.

---

<!-- 1.3 -->

# Foreground, background, jobs

```console
dara@ubuntu:~$ sleep 300 &
[1] 4812
dara@ubuntu:~$ jobs
[1]+  Running    sleep 300 &
```

- A command runs in the **foreground** (shell waits). Add **`&`** to run in the **background**.
- **`jobs`** lists them · **`Ctrl+Z`** pause · **`bg`**/**`fg`** background/foreground.

A background job **ends when you close the shell**. To run permanently → a **service** (next video).

---

<!-- 1.4 -->

# Stopping a process: kill

```console
dara@ubuntu:~$ kill 4812
[1]+  Terminated  sleep 300
```

`kill PID` sends a **signal** (a message to a process):

- Default **TERM**: polite "please shut down" (lets it clean up).
- **`kill -9`** (KILL): force-stop, no cleanup, only when TERM fails.

Killing another user's / system process needs `sudo`. **Workflow:** find the bad process (`ps`/`top`) → **`kill`** it. (Malware may ignore signals or kill *your* tools.)

---

<!-- 1.5 -->
<!-- layout: recap -->

# Recap: seeing and stopping

- **`ps aux`** / **`top`** show what's running, a defender's first scan.
- **`&`** / **`jobs`** / **`fg`** / **`bg`** manage background work (ends when the shell closes).
- **`kill`** sends TERM (polite) or **`-9`** KILL (force); find → kill.

**Next video:** services, systemd, and what's listening on the network.

---

<!-- 2.1 -->
<!-- layout: title -->

# Processes and Services

## Video 2 · Services, systemd, and What Is Listening

Linux for Security · Section 6

In this video, you will learn:

- Services (daemons) and systemd
- Controlling services with `systemctl`
- Finding what is listening: `ss`

---

<!-- 2.2 -->

# Services and systemd

A **service** (daemon) runs in the background, starts at **boot**, and stays running, web server, SSH, database. How a machine works with nobody logged in.

On Ubuntu, **systemd** manages services — and systemd **is PID 1** (the init process from course 02). It launches and supervises them.

**Security:**

- Services are the **exposed surface** — what an attacker reaches first.
- **Persistence lives here:** attackers install as a service to survive reboots.

---

<!-- 2.3 -->

# Controlling services: systemctl

```console
dara@ubuntu:~$ systemctl status ssh
     Loaded: loaded (...; enabled)
     Active: active (running) since ...
```

`systemctl <action> <service>`:

- **`status`** — running? **enabled** (starts at boot)?
- **`start`/`stop`** — on/off **now** · **`enable`/`disable`** — at **boot** · **`restart`**.

**Hardening rule:** disable + stop services you don't need — `sudo systemctl disable --now <service>`. "If you're not using it, turn it off."

---

<!-- 2.4 -->

# What is listening: ss

```console
dara@ubuntu:~$ sudo ss -tlnp
LISTEN  0.0.0.0:22     sshd
LISTEN  0.0.0.0:80     nginx
LISTEN  127.0.0.1:3306 mysqld
```

The key security check: **what can an attacker reach?** Each listening port is a door.

- **`0.0.0.0`** = all interfaces, reachable **from the network**.
- **`127.0.0.1`** = localhost only, **local**. Far safer.

Spot a **backdoor** (unexpected listening port); close what you don't need.

---

<!-- 2.5 -->
<!-- layout: recap -->

# Recap: services and listening

- A **service** runs at boot via **systemd** (PID 1), the exposed surface and where persistence hides.
- **`systemctl`** controls services now and at boot; **disable + stop** what you don't need.
- **`ss -tlnp`** shows what's listening; **`0.0.0.0`** (network) vs **`127.0.0.1`** (local).
- Every needless listening service is attack surface.

**Next lesson:** installing and updating software, packages and updates.
