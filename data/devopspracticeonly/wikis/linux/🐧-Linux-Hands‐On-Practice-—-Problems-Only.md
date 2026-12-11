# 🐧 Linux Hands-On Practice — Problems Only

**Environment:** Amazon Linux / RHEL / CentOS / Ubuntu
**Level:** Basic → Intermediate → Advanced → Troubleshooting
**Goal:** DevOps / AWS / Linux Interview Preparation

---

# 1. Linux Basics

## Problem 1 — User & Host

1. Find the current logged-in username.
2. Find the hostname of the server.
3. Display the current date and time.
4. Display your current working directory.

## Problem 2 — Directory Operations

1. Create a directory called `devops`.
2. Inside it, create `linux/practice`.
3. Navigate to `practice`.
4. Return to your home directory.

## Problem 3 — File Operations

Create and manage the following files:

```text
app.txt
dev.txt
test.txt
prod.txt
```

Tasks:

1. Create `app.txt`.
2. Create `dev.txt`, `test.txt`, and `prod.txt`.
3. Copy `app.txt` to `app-backup.txt`.
4. Rename `app.txt` to `application.txt`.
5. Move `application.txt` to `/tmp`.
6. Delete the backup file.

---

# 2. File Searching & Content

## Problem 4 — File Content

Create `application.log` containing several lines with:

* INFO messages
* WARNING messages
* ERROR messages

Tasks:

1. Display the complete file.
2. Display the first 10 lines.
3. Display the last 10 lines.
4. Continuously monitor the file while adding new log entries.

## Problem 5 — Log Search

Given a large `application.log`:

1. Find all `ERROR` entries.
2. Perform a case-insensitive search for `error`.
3. Display matching line numbers.
4. Search recursively for `ERROR` under `/var/log`.

## Problem 6 — Find Files

On the server:

1. Find a file named `application.log`.
2. Find all files larger than 100 MB.
3. Find all files larger than 500 MB under `/var/log`.
4. Identify which directories are consuming the most space.

---

# 3. Permissions & Ownership

## Problem 7 — File Permissions

Create:

```text
script.sh
secret.txt
public.txt
```

Set the following requirements:

1. `script.sh` should be executable.
2. `secret.txt` should only be accessible by its owner.
3. `public.txt` should have standard read permissions for everyone.
4. Verify all permissions.

## Problem 8 — Ownership

1. Create a user named `devops`.
2. Create a group named `developers`.
3. Change the owner of `application.log` to `devops`.
4. Change its group to `developers`.
5. Change ownership recursively for `/opt/application`.

---

# 4. Users & Groups

## Problem 9 — User Management

Perform the following:

1. Create user `devops`.
2. Create a home directory for the user.
3. Set a password.
4. Create group `developers`.
5. Add `devops` to `developers`.
6. Verify the user's UID, GID, and groups.
7. Switch to the `devops` user.
8. Delete the user after completing the exercise.

---

# 5. Process Management

## Problem 10 — Process Investigation

A server administrator reports that an application is consuming excessive resources.

Investigate:

1. List running processes.
2. Find the application process.
3. Identify its PID.
4. Display the process tree.
5. Identify the process consuming the highest CPU.
6. Stop the process gracefully.
7. If it does not respond, terminate it forcefully.

---

# 6. CPU & Memory Troubleshooting

## Problem 11 — High CPU

Your EC2 server suddenly reaches **95–100% CPU utilization**.

Determine:

1. Which process is consuming the CPU?
2. What is its PID?
3. How long has the process been running?
4. What other processes are consuming significant CPU?
5. How would you safely stop the problematic process?

## Problem 12 — High Memory

A server has very low available memory.

Investigate:

1. Total memory.
2. Used memory.
3. Available memory.
4. Swap usage.
5. Top memory-consuming processes.
6. Whether a particular application could be causing a memory leak.

---

# 7. Disk Troubleshooting

## Problem 13 — Disk 100% Full

Your production server reports:

```text
No space left on device
```

Investigate:

1. Determine which filesystem is full.
2. Determine whether the problem is disk capacity or inode exhaustion.
3. Identify the largest directories.
4. Identify files larger than 1 GB.
5. Determine whether logs are consuming the space.
6. Safely recover disk space.

## Problem 14 — Jenkins Disk Issue

Jenkins reports:

```text
Disk space is below threshold
```

Investigate:

1. Check overall disk usage.
2. Identify which Jenkins directories are consuming space.
3. Find large workspace directories.
4. Check Jenkins logs.
5. Check whether old build artifacts are consuming space.
6. Clean unnecessary data without deleting Jenkins configuration.

---

# 8. Linux Networking

## Problem 15 — Network Investigation

On an EC2 instance:

1. Find the private IP address.
2. Display the routing table.
3. Check whether the server has internet connectivity.
4. Check DNS resolution.
5. Identify listening TCP ports.
6. Identify established connections.

## Problem 16 — Port Connectivity

An application should be available on port `8080`.

Investigate:

1. Is anything listening on port `8080`?
2. Which process owns the port?
3. Can you connect to port `8080` locally?
4. Can another server connect to port `8080`?
5. What could prevent external connectivity?

---

# 9. DNS Troubleshooting

## Problem 17 — DNS Failure

A server can communicate with an IP address but cannot access websites using domain names.

Investigate:

1. Test connectivity to an external IP.
2. Test connectivity using a domain name.
3. Verify DNS resolution.
4. Inspect the server's DNS configuration.
5. Determine whether the issue is network connectivity or DNS.

---

# 10. SSH Troubleshooting

## Problem 18 — SSH Connection Failure

You cannot SSH into an EC2 instance.

Investigate:

1. Verify the SSH command.
2. Check the SSH key permissions.
3. Check whether the SSH service is running.
4. Check whether port `22` is listening.
5. Check SSH logs.
6. Verify the username.
7. Identify possible AWS Security Group issues.

---

# 11. Nginx Troubleshooting

## Problem 19 — Nginx Not Accessible

Nginx is installed but users cannot access the website.

Investigate:

1. Check whether Nginx is running.
2. Check whether port `80` is listening.
3. Test Nginx locally.
4. Check Nginx logs.
5. Check the server firewall.
6. Check AWS Security Group rules.
7. Determine the root cause.

---

# 12. Application Troubleshooting

## Problem 20 — Process Running but Application Unavailable

An application process is running, but users receive connection errors.

Investigate:

1. Verify the application process.
2. Identify its PID.
3. Check listening ports.
4. Check the application logs.
5. Test the application locally.
6. Check the application's binding address.
7. Check firewall/Security Group configuration.
8. Determine the root cause.

---

# 13. Services

## Problem 21 — Service Failure

A production service named `myapp` is not working.

Investigate:

1. Check its current status.
2. Determine whether it is running.
3. Attempt to start it.
4. Restart it if required.
5. Check whether it starts automatically after reboot.
6. Investigate its system logs.

---

# 14. Environment Variables

## Problem 22 — Application Environment

An application requires:

```text
APP_ENV=production
APP_PORT=8080
```

Tasks:

1. Set the variables for the current session.
2. Verify them.
3. Make them persistent for the user.
4. Start a new shell and verify that they remain available.

---

# 15. Linux Logs

## Problem 23 — Application Error Investigation

Users report intermittent application failures.

Investigate:

1. View recent system logs.
2. Follow logs in real time.
3. Filter logs for errors.
4. Check logs for a specific service.
5. Identify the approximate time when failures started.
6. Determine the likely cause from the logs.

---

# 16. Cron Jobs

## Problem 24 — Scheduled Backup

You need to run the following backup script:

```text
/home/ec2-user/backup.sh
```

Requirements:

1. Run it every day at **2:00 AM**.
2. Verify the scheduled job.
3. Test the script manually.
4. Verify that the scheduled job is configured correctly.

## Problem 25 — Frequent Monitoring

Create a scheduled task that executes a monitoring script every **5 minutes**.

Verify:

1. Cron configuration.
2. Script permissions.
3. Script execution.
4. Execution results.

---

# 17. Shell Scripting

## Problem 26 — Server Health Check

Create a shell script that checks:

* Hostname
* Current user
* Disk usage
* Memory usage
* CPU/load information
* Running processes

The script should display a simple server health report.

## Problem 27 — File Check Script

Create a script that checks whether the following file exists:

```text
/etc/passwd
```

The script should display an appropriate message depending on the result.

## Problem 28 — Multiple Server Check

Create a list containing:

```text
server1
server2
server3
```

Loop through the list and perform a basic connectivity check for each server.

---

# 18. Sudo & Root

## Problem 29 — Permission Investigation

A user reports:

```text
sudo: permission denied
```

Investigate:

1. Identify the current user.
2. Check the user's sudo privileges.
3. Determine whether the user has administrative access.
4. Identify what configuration would need to be changed.

---

# 19. Advanced Troubleshooting Scenarios

## Problem 30 — Production Server Slow

A production EC2 instance has suddenly become slow.

Investigate systematically:

1. CPU
2. Memory
3. Swap
4. Disk
5. Disk I/O
6. Processes
7. Network
8. Logs

Determine the most likely bottleneck.

## Problem 31 — Application Returns 502

Nginx is running, but users receive:

```text
502 Bad Gateway
```

Investigate:

1. Nginx status.
2. Nginx logs.
3. Backend application process.
4. Backend listening port.
5. Local connectivity between Nginx and backend.
6. Application logs.
7. Configuration issues.

## Problem 32 — Server Cannot Write Files

An application fails with:

```text
Permission denied
```

Investigate:

1. File ownership.
2. Directory ownership.
3. File permissions.
4. Directory permissions.
5. Running user of the application.
6. Disk capacity.
7. Possible filesystem restrictions.

## Problem 33 — Port Already in Use

You try to start an application on port `8080`, but it fails because the port is already occupied.

Determine:

1. Which process is using port `8080`.
2. Its PID.
3. Whether the process should be stopped.
4. Whether the application can use another port.

## Problem 34 — Log File Growing Rapidly

A production log file is consuming several GB of disk space.

Investigate:

1. Which log is growing.
2. Which application is generating it.
3. Why the log is growing rapidly.
4. Current disk usage.
5. How to safely control the log growth.
6. How to prevent the issue from recurring.

---

# 🚀 20. Final Challenge

## Problem 35 — Complete DevOps Server Troubleshooting

You receive an alert:

> **Production application is down. Server CPU is high, disk usage is 95%, users cannot connect, and SSH access is intermittently failing.**

Perform a complete investigation.

Check:

```text
CPU
Memory
Disk
Inodes
Processes
Ports
Network
DNS
SSH
Application
Nginx
Logs
Permissions
```

### Your Task

**Find the root cause, fix the issue, and verify that the application is working again.**

> Do not restart the server unless you can justify why it is necessary.

---

# 🎯 Interview Troubleshooting Framework

For every troubleshooting problem, follow this approach:

```text
1. OBSERVE
      ↓
2. IDENTIFY
      ↓
3. INVESTIGATE
      ↓
4. FIND ROOT CAUSE
      ↓
5. FIX
      ↓
6. VERIFY
      ↓
7. PREVENT RECURRENCE
```

---

# ✅ Practice Rules

```text
✓ Try the problem yourself first
✓ Do not look for commands immediately
✓ Think about the problem before troubleshooting
✓ Check one layer at a time
✓ Identify the root cause
✓ Fix the issue
✓ Verify the fix
✓ Document the root cause
```

**This is a problems-only practice sheet — no commands, hints, or solutions are included.**
