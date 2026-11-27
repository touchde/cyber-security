# Section 13: Practical Project: A Hardened Web Server — Video Scripts

Two videos, about 10 minutes in total. Slide IDs match [`slides.md`](slides.md). The teacher builds the server live in the Ubuntu VM and tests it from the host computer. Snapshot the VM before recording.

| Video | Title | Slides | Length |
|---|---|---|---|
| 1 | Planning, Installing, and Hardening | 1.1–1.6 | about 5 min |
| 2 | Verifying From the Outside, and What's Next | 2.1–2.5 | about 5 min |

---

## Video 1 — Planning, Installing, and Hardening

### 1.1 — Title

**Show:** slide 1.1

**Say:** This is the final project, and it uses every lesson in this course. We'll build what thousands of real servers are: a Linux machine serving a website. Then we'll harden it, and prove it's hardened by testing it from outside. Use only machines you own, and take a snapshot before you start.

**Time:** about 0:25

### 1.2 — The goal: decide "secure enough" first

**Show:** slide 1.2

**Say:** Before building anything, decide what "secure enough" means. The finished server must do six things. Serve a web page on port 80. Allow administration only over SSH with a key, with no passwords and no root login. Block everything else with a firewall. Ban brute-force attempts automatically. Reveal as little as possible about its software. And stay patched automatically. Write these down. This is how professionals work: plan the goals, build to them, then prove each one. Every goal maps to a lesson, and every goal will be tested, not assumed.

**Time:** about 0:45

### 1.3 — Installing nginx

**Show:** slide 1.3

**Do:** Run `sudo apt install nginx`, write the page with `sudo tee`, then `sudo ss -tlnp | grep nginx`.

**Say:** A web server is a service that answers web requests, and nginx is one of the most widely used. Install it with apt, and it starts as a running, enabled service. Put your own page in place: web pages live in var-www-html, which belongs to root. Here's a useful trick: echo the text and pipe it into sudo tee, because sudo doesn't apply to the redirect arrow, so sudo echo with an arrow would fail. Then check nginx is listening: port 80 on 0.0.0.0, so the site is reachable from the network. Goal one is done; now the job is making sure only the right things are reachable.

**Time:** about 0:50

### 1.4 — Applying the checklist

**Show:** slide 1.4

**Do:** Install unattended-upgrades and fail2ban, set up ufw, then apply the SSH settings from lesson 11.

**Say:** Now lesson 12's checklist, step by step. Patch, and install unattended-upgrades so security fixes arrive automatically. Install fail2ban to ban brute force. Set up the firewall: default deny incoming, allow OpenSSH first, then allow Nginx HTTP, then enable. That leaves exactly two ways in. For SSH, set up key login from the laptop, then set PermitRootLogin no and PasswordAuthentication no, restart, and test the key in a second session before closing the first. And finally, list running services and remove anything the web server doesn't need.

**Time:** about 0:50

### 1.5 — Reveal less: server_tokens off

**Show:** slide 1.5

**Do:** Add `server_tokens off;` in `/etc/nginx/nginx.conf`, run `sudo nginx -t`, then `sudo systemctl reload nginx`.

**Say:** One more layer. By default, nginx announces its exact version in every response, which helps attackers look up known vulnerabilities for that version, exactly what we saw with curl in the networking lesson. Turn it off with server_tokens off, inside the http block of nginx.conf. Then, before applying it, run nginx dash-t, which tests the configuration. It says the syntax is ok and the test is successful, so we reload. That habit, test before you apply, means a typo can never take the site down.

**Time:** about 0:45

### 1.6 — Recap

**Show:** slide 1.6

**Say:** So far: we wrote six goals first. nginx is installed, our page is in place, and it's listening on port 80. The checklist is applied: automatic patching, SSH keys only, a default-deny firewall, fail2ban, and extras removed. And server_tokens is off, tested with nginx dash-t. Next, the step most people skip and the one that matters most: proving it from the outside.

**Time:** about 0:25

---

## Video 2 — Verifying From the Outside, and What's Next

### 2.1 — Title

**Show:** slide 2.1

**Say:** Now we test the server the way an attacker sees it, from another machine. Then we check every goal, and look at where the program goes from here.

**Time:** about 0:20

### 2.2 — Verify from the outside

**Show:** slide 2.2

**Do:** From the laptop, run `curl -I http://<vm-address>`, then the forced-password `ssh`, then `ssh root@…`, then a normal key login.

**Say:** From the laptop, against my own VM. curl dash-I gets 200 OK, so the site works, and look at the Server header: just nginx, no version number, because of server_tokens off. Now try to log in with a password, forcing it with dash-o PubkeyAuthentication equals no: Permission denied, publickey. Only keys are accepted, so password guessing has nothing to guess. Try root: denied as well. And my normal key login works. On the server, ufw status shows exactly two ways in, OpenSSH and Nginx HTTP, and a connection to any other port from the laptop simply times out.

**Time:** about 0:55

### 2.3 — Every goal, proven

**Show:** slide 2.3

**Say:** Now check the six goals against the proof. Serve a page: curl returns 200 OK. SSH key only: password and root logins are refused. Block the rest: ufw shows two rules, and other ports time out. Ban brute force: fail2ban-client shows the sshd jail running. Reveal little: the Server header has no version. Stay patched: unattended-upgrades is enabled. Every goal is not just configured but proven, and the outside tests are the ones that show what an attacker would really find. That's the step people skip, and it's the one that matters most.

**Time:** about 0:45

### 2.4 — What you built, and what's next

**Show:** slide 2.4

**Say:** Look at what you've done. You built and hardened a real web server using every lesson in this course: the shell, files, users and permissions, services, packages, pipes, networking, logs, SSH, and hardening. This is genuinely the kind of work administrators and security engineers do every day. Write it up, your goals, your commands, and your outside test results, as the first piece in your portfolio. Where next? Networking explains what's really happening under ports, addresses, and firewalls. Scripting and Python let you automate this whole build. The Home Lab puts this server on a network with an attacker machine, so you can attack your own hardening, legally, in your own lab. And Endpoint Hardening and Security Operations take this to a professional level.

**Time:** about 0:55

### 2.5 — Recap

**Show:** slide 2.5

**Say:** You started this course having never used a Linux shell. You're finishing it having built, hardened, and verified a real server from the command line. Plan the goals, build, harden, and prove it from outside, and write it up. That's a solid foundation, and it's the ground the rest of this program stands on. Well done. The next course is Networking for Security.

**Time:** about 0:30
