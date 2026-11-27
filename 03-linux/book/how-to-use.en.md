## How to Use This Book

This is the third course in a cyber security program. It assumes Security Fundamentals and How Computers Work, but no Linux and no command-line experience. It has 13 sections, and each builds on the ones before, so read them in order.

Every section follows the same plan: **What You Will Learn** and **Before You Start**; numbered **topics**, one idea each; **Common Mistakes**; and **Summary**, **Check Your Understanding**, and **Practice**, with answers and worked examples.

**This is a hands-on book.** From section 3 on, almost every topic shows a real command and its real output. Section 2 shows you how to install Ubuntu in a virtual machine; do that first, then type every command yourself. Reading about the shell teaches little; using it teaches a lot.

**How commands are shown.** A command and its output appear together in a dark panel. The part before `$`, such as `dara@ubuntu:~$`, is the prompt: the user, the computer, and the current directory. You type only what comes after the `$`. In the last sections, a second prompt, `dara@laptop:~$`, means a command run from your own computer to test the server from outside.

**Work safely.** Everything happens in your own virtual machine, which satisfies the one rule of this program: only test systems you own, or have written permission to test. Some commands delete files or change the firewall and SSH; the book warns you each time. Take a snapshot of your VM before anything risky, and you can always undo a mistake. Addresses, keys, and log entries in examples are from a practice machine or made up.

**The through-line.** Each skill is tied to security: permissions to least privilege, processes and services to finding malware and persistence, logs to detection, SSH to remote attack and defense, and hardening to defense in depth. The final section brings everything together in one project: building and hardening a real web server, then proving it from the outside.
