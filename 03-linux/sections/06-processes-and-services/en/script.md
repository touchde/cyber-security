# Section 6: Processes and Services — Video Scripts

Two videos, about 9 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher types the commands live in the Ubuntu VM.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Seeing and Stopping Processes | 1.1–1.5 | about 4.5 min |
| 2 | Services, systemd, and What Is Listening | 2.1–2.5 | about 4.5 min |

---

## Video 1 — Seeing and Stopping Processes

### 1.1 — Title

**Show:** slide 1.1

**Say:** From How Computers Work, a process is a running program. In this lesson we see and control the processes and services on a real Linux system, which is the daily work of keeping a server healthy and of hunting for intruders. First, how to see what's running, and how to stop it.

**Time:** about 0:25

### 1.2 — What is running: ps and top

**Show:** slide 1.2

**Do:** Run `ps aux | head`, then `top`, then `q`.

**Say:** A running system has many processes, and two commands show them. ps gives a snapshot, and the common form ps aux lists every process with useful columns: the user who owns it, the PID, its CPU and memory use, and the command. Notice PID 1 is init, the first process and ancestor of all, and sshd runs as root. top, or the friendlier htop if it's installed, shows the same information live and sorted by CPU use, updating every second, like a task manager in the terminal; press q to quit. These two are a defender's first move on any system. A SOC analyst scans the process list for the abnormal: a strange name, a process owned by an unexpected user, one eating CPU for no reason, or an unusual parent like a web server spawning a shell. Malware is a process, and finding it begins here.

**Time:** about 0:55

### 1.3 — Foreground, background, jobs

**Show:** slide 1.3

**Do:** Run `sleep 300 &`, then `jobs`.

**Say:** When you run a command it normally runs in the foreground: the shell waits for it to finish before giving the prompt back. For a long command, you can send it to the background by adding an ampersand, and keep working. In the demo, the ampersand ran sleep in the background, and the shell printed its job number in brackets and its PID, then returned the prompt immediately. jobs lists what's running in the background of this shell. Other controls: Ctrl+Z pauses the foreground command and backgrounds it, bg resumes a paused job in the background, and fg brings a background job to the foreground. One important limit: a backgrounded job still ends when you close the shell. To keep a program running permanently, you use a service, which is the next video.

**Time:** about 0:50

### 1.4 — Stopping a process: kill

**Show:** slide 1.4

**Do:** Run `kill 4812` (the sleep's PID).

**Say:** To stop a process, you send it a signal with kill. Despite the name, kill sends any signal, not just "die"; a signal is a small message to a process. You give kill the PID. By default it sends the TERM, or terminate, signal, a polite "please shut down" that lets the program clean up first. If a process ignores it and is stuck, kill dash-9 sends the KILL signal, which force-stops it immediately with no chance to clean up, so use it only when the polite version fails. You need the right permissions: you can kill your own processes, but killing another user's or a system process needs sudo. Signals matter both ways in security: a defender uses kill to stop a malicious process once found, while an attacker's malware may try to ignore termination signals to stay alive, or kill your security tools to blind you. The workflow is: find the bad process with ps or top, then stop it with kill.

**Time:** about 0:55

### 1.5 — Recap

**Show:** slide 1.5

**Say:** So: ps aux and top show what's running, a defender's first scan. The ampersand, jobs, fg, and bg manage background work, which ends when you close the shell. And kill sends a polite TERM, or dash-9 for a forced KILL. Find, then kill. Next, the programs that run permanently in the background, services, and how to see what's reachable over the network.

**Time:** about 0:25

---

## Video 2 — Services, systemd, and What Is Listening

### 2.1 — Title

**Show:** slide 2.1

**Say:** In this video: services, the programs that run permanently in the background; systemd, which manages them; and the single most important network-security check on a machine, finding what's listening.

**Time:** about 0:20

### 2.2 — Services and systemd

**Show:** slide 2.2

**Say:** Most of what a server does runs not as a command you typed but as a service, also called a daemon: a program that runs in the background, starts automatically at boot, and is kept running, a web server, the SSH server, a database. Services are how a machine does its job with nobody logged in. On modern Linux including Ubuntu, services are managed by systemd, the system and service manager. Recall from How Computers Work that init is PID 1, the first process; on these systems, that first process is systemd, and it starts and supervises all the services. Why does this matter for security? First, services are the exposed surface: a service like SSH or a web server listens for connections, so it's what an attacker reaches first, and knowing your services means knowing your attack surface. Second, persistence lives here: because systemd starts services at boot and keeps them running, attackers love to install themselves as a service, so their malware survives reboots. Checking for unexpected services is a key investigation step.

**Time:** about 1:00

### 2.3 — Controlling services: systemctl

**Show:** slide 2.3

**Do:** Run `systemctl status ssh`.

**Say:** You control services with systemctl, in the pattern systemctl action service. status shows whether a service is running, shown as active, and crucially whether it's enabled, meaning set to start at boot, or disabled. start and stop turn a service on or off now. enable and disable set whether it starts at boot. And restart stops and starts it, often needed after changing its config. Changing services needs sudo. Two distinctions to hold: running versus enabled, active right now versus set to auto-start. For security, systemctl is central to hardening: a core step is to disable and stop services you don't need, because every running service is attack surface. "If you're not using it, turn it off" is one of the simplest, most effective hardening rules, and systemctl disable dash-dash-now is how you do it.

**Time:** about 0:55

### 2.4 — What is listening: ss

**Show:** slide 2.4

**Do:** Run `sudo ss -tlnp`.

**Say:** A service only matters to an attacker if it's reachable over the network. The command ss, socket statistics, shows what's listening for connections; the useful form is ss dash-t-l-n-p: TCP, listening, numeric, with the program. Read it carefully, because this is one of the most important security checks on any machine. Port 22 is SSH, 80 is the web server, 3306 is MySQL, and each open port is a door. Now the key detail: zero-dot-zero-dot-zero-dot-zero means listening on all network interfaces, reachable from other machines on the network, while 127-dot-0-dot-0-dot-1 means localhost only, reachable only from this machine. That difference is huge, MySQL on localhost is far safer than on all interfaces. This single command answers "what can an attacker reach on this machine?" A hardening review runs it and asks of every port, do we actually need this exposed? And an incident responder runs it to spot a backdoor, an unexpected port listening for the attacker's connection.

**Time:** about 1:00

### 2.5 — Recap

**Show:** slide 2.5

**Say:** To recap: a service runs at boot via systemd, which is PID 1, and services are the exposed surface and where persistence hides. systemctl controls services now and at boot, and you disable and stop what you don't need. And ss dash-t-l-n-p shows what's listening, with zero-zero-zero-zero meaning reachable from the network versus 127-0-0-1 meaning local only. Every needless listening service is attack surface. You can now see and control what runs on a Linux system. Next lesson, we look at how software is installed and kept up to date: packages and updates.

**Time:** about 0:30
