Yes. I’ll convert the uploaded Linux lab into a **clean, neat, fully copyable table format**, while keeping the original content and commands. 

# 🐧 Linux File Viewing & Searching — Hands-On Lab

**Environment:** Amazon Linux / RHEL / CentOS / Ubuntu
**Level:** Basic → Intermediate → DevOps Troubleshooting

---

## 1. Linux Commands Quick Reference

| Command        | Purpose                          | Example                            |
| -------------- | -------------------------------- | ---------------------------------- |
| `head`         | View beginning of file           | `head application.log`             |
| `head -n 5`    | View first 5 lines               | `head -n 5 application.log`        |
| `tail`         | View end of file                 | `tail application.log`             |
| `tail -n 5`    | View last 5 lines                | `tail -n 5 application.log`        |
| `tail -f`      | Monitor file in real time        | `tail -f application.log`          |
| `grep`         | Search file content              | `grep "ERROR" application.log`     |
| `grep -i`      | Case-insensitive search          | `grep -i "error" application.log`  |
| `grep -n`      | Show matching line numbers       | `grep -n "ERROR" application.log`  |
| `grep -c`      | Count matching lines             | `grep -c "ERROR" application.log`  |
| `grep -r`      | Recursive content search         | `grep -r "ERROR" logs/`            |
| `grep -ri`     | Recursive + case-insensitive     | `grep -ri "error" logs/`           |
| `grep -rn`     | Recursive + line numbers         | `grep -rn "ERROR" logs/`           |
| `grep -v`      | Exclude matching lines           | `grep -v "Backup" application.log` |
| `find -name`   | Find file by name                | `find . -name "*.log"`             |
| `find -iname`  | Case-insensitive filename search | `find . -iname "test.txt"`         |
| `find -type f` | Find regular files               | `find . -type f`                   |
| `find -type d` | Find directories                 | `find . -type d`                   |
| `find -size`   | Find files by size               | `find . -type f -size +100M`       |

---

# 2. Practice Environment

### Create directories

```bash
mkdir -p ~/linux-search-lab/{logs,app,backup,data}
cd ~/linux-search-lab
```

### Create application log

```bash
cat > logs/application.log <<'EOF'
2026-09-15 09:00:01 INFO Application started
2026-09-15 09:01:12 INFO Database connection successful
2026-09-15 09:02:33 INFO User login successful
2026-09-15 09:03:45 WARNING High memory usage detected
2026-09-15 09:04:21 INFO API request received
2026-09-15 09:05:10 ERROR Database connection failed
2026-09-15 09:05:15 ERROR Database timeout
2026-09-15 09:06:30 INFO Database connection restored
2026-09-15 09:07:12 WARNING API response time is high
2026-09-15 09:08:45 INFO Application running
2026-09-15 09:09:10 ERROR Payment service failed
2026-09-15 09:10:30 INFO Payment service recovered
2026-09-15 09:11:20 INFO User logout
2026-09-15 09:12:00 WARNING Disk usage reached 80%
2026-09-15 09:13:10 INFO Backup started
2026-09-15 09:14:30 INFO Backup completed
2026-09-15 09:15:00 ERROR Backup verification failed
EOF
```

### Create Nginx log

```bash
cat > logs/nginx.log <<'EOF'
10.0.1.10 GET / 200
10.0.1.11 GET /login 200
10.0.1.12 GET /api/users 200
10.0.1.13 GET /api/orders 500
10.0.1.14 GET /payment 200
10.0.1.15 GET /api/products 404
10.0.1.16 GET /login 200
10.0.1.17 GET /checkout 502
10.0.1.18 GET / 200
10.0.1.19 GET /api/users 500
EOF
```

### Create files for `find`

```bash
touch data/app.log
touch data/test.txt
touch data/config.txt
touch data/database.log
touch app/config.yaml
touch app/application.conf
touch backup/backup.log
```

---

# 3. `head` — View Beginning of File

| Problem | Task                               | Solution                         |
| ------- | ---------------------------------- | -------------------------------- |
| 1       | Display first 10 lines             | `head logs/application.log`      |
| 2       | Display first 5 lines              | `head -n 5 logs/application.log` |
| 3       | Display first 3 lines of nginx log | `head -n 3 logs/nginx.log`       |

Alternative:

```bash
head -5 logs/application.log
```

---

# 4. `tail` — View End of File

| Problem | Task                       | Solution                         |
| ------- | -------------------------- | -------------------------------- |
| 4       | Display last 10 lines      | `tail logs/application.log`      |
| 5       | Display last 5 lines       | `tail -n 5 logs/application.log` |
| 6       | Display last 3 nginx lines | `tail -n 3 logs/nginx.log`       |

---

# 5. `tail -f` — Real-Time Log Monitoring

**Use case:** Production application troubleshooting.

### Start monitoring

```bash
tail -f logs/application.log
```

Open another terminal:

```bash
echo "2026-09-15 10:00:00 ERROR New application failure" >> ~/linux-search-lab/logs/application.log
```

The new entry should appear automatically.

### Exit

```text
Ctrl + C
```

---

# 6. `grep` — Search File Content

| Problem | Requirement    | Command                               |
| ------- | -------------- | ------------------------------------- |
| 8       | Find `ERROR`   | `grep "ERROR" logs/application.log`   |
| 9       | Find `INFO`    | `grep "INFO" logs/application.log`    |
| 10      | Find `WARNING` | `grep "WARNING" logs/application.log` |

### Key concept

```text
grep = Search inside file content
```

---

# 7. Case-Insensitive Search

| Option    | Meaning          |
| --------- | ---------------- |
| `grep`    | Case-sensitive   |
| `grep -i` | Case-insensitive |

### Example

```bash
grep -i "error" logs/application.log
```

This searches for:

```text
ERROR
error
Error
ErRoR
```

---

# 8. Count Matching Lines

| Problem | Requirement         | Command                                |
| ------- | ------------------- | -------------------------------------- |
| 12      | Count ERROR entries | `grep -c "ERROR" logs/application.log` |
| 13      | Count INFO entries  | `grep -c "INFO" logs/application.log`  |

---

# 9. Show Line Numbers

### Find ERROR lines with line numbers

```bash
grep -n "ERROR" logs/application.log
```

Example:

```text
6:2026-09-15 09:05:10 ERROR Database connection failed
7:2026-09-15 09:05:15 ERROR Database timeout
```

---

# 10. Combine `grep` Options

| Requirement                                  | Command                                 |
| -------------------------------------------- | --------------------------------------- |
| Case-insensitive ERROR search + line numbers | `grep -in "error" logs/application.log` |
| Count ERROR                                  | `grep -c "ERROR" logs/application.log`  |
| ERROR + line numbers                         | `grep -n "ERROR" logs/application.log`  |

---

# 11. Recursive Search

### Concept

```text
grep      → Search content in a file
grep -r   → Search content recursively in directories
```

| Requirement                    | Command                   |
| ------------------------------ | ------------------------- |
| Search ERROR in logs directory | `grep -r "ERROR" logs/`   |
| Search INFO recursively        | `grep -r "INFO" logs/`    |
| Search ERROR case-insensitive  | `grep -ri "error" logs/`  |
| Search ERROR + line numbers    | `grep -rn "ERROR" logs/`  |
| Search HTTP 500                | `grep -r "500" logs/`     |
| Search failed case-insensitive | `grep -ri "failed" logs/` |

---

# 12. Search and Exclude

### Search ERROR but exclude Backup

```bash
grep "ERROR" logs/application.log | grep -v "Backup"
```

### Important

```text
grep -v = Exclude / NOT
```

---

# 13. `find` — Search Files and Directories

### Important difference

| Tool   | Searches            |
| ------ | ------------------- |
| `grep` | File **content**    |
| `find` | Files / directories |

### Examples

| Problem | Requirement            | Command                                    |
| ------- | ---------------------- | ------------------------------------------ |
| 25      | Find `test.txt`        | `find ~/linux-search-lab -name "test.txt"` |
| 26      | Find all `.log` files  | `find ~/linux-search-lab -name "*.log"`    |
| 27      | Find all `.txt` files  | `find ~/linux-search-lab -name "*.txt"`    |
| 28      | Find all `.conf` files | `find ~/linux-search-lab -name "*.conf"`   |

---

# 14. Case-Insensitive `find`

```bash
find ~/linux-search-lab -iname "test.txt"
```

| Option   | Meaning          |
| -------- | ---------------- |
| `-name`  | Case-sensitive   |
| `-iname` | Case-insensitive |

---

# 15. Find by File Type

| Requirement            | Command                                         |
| ---------------------- | ----------------------------------------------- |
| Find all regular files | `find ~/linux-search-lab -type f`               |
| Find all directories   | `find ~/linux-search-lab -type d`               |
| Find all log files     | `find ~/linux-search-lab -type f -name "*.log"` |

---

# 16. Find Large Files

| Requirement              | Command                                       |
| ------------------------ | --------------------------------------------- |
| Files larger than 100 MB | `find ~/linux-search-lab -type f -size +100M` |
| Files larger than 500 MB | `sudo find / -type f -size +500M 2>/dev/null` |
| Files larger than 1 GB   | `sudo find / -type f -size +1G 2>/dev/null`   |

---

# 17. Create Large File for Practice

Create a 200 MB file:

```bash
dd if=/dev/zero of=data/large-file.dat bs=1M count=200
```

Find it:

```bash
find ~/linux-search-lab -type f -size +100M
```

Delete it:

```bash
rm data/large-file.dat
```

---

# 18. Real DevOps Scenarios

## Scenario 1 — Application Error

**Problem:** Application is failing randomly.

### Tasks

| # | Task                           |
| - | ------------------------------ |
| 1 | Find all errors                |
| 2 | Display error line numbers     |
| 3 | Count errors                   |
| 4 | Find warnings                  |
| 5 | Find database-related problems |
| 6 | Find payment-related problems  |

### Solution

```bash
grep "ERROR" logs/application.log

grep -n "ERROR" logs/application.log

grep -c "ERROR" logs/application.log

grep "WARNING" logs/application.log

grep -i "database" logs/application.log

grep -i "payment" logs/application.log
```

---

## Scenario 2 — EC2 Disk Usage 95%

**Requirement:** Find files larger than 500 MB.

```bash
sudo find / -type f -size +500M 2>/dev/null
```

Find files larger than 1 GB:

```bash
sudo find / -type f -size +1G 2>/dev/null
```

---

## Scenario 3 — Monitor Production Logs

Monitor the application log:

```bash
tail -f logs/application.log
```

In another terminal:

```bash
echo "ERROR deployment failed" >> logs/application.log
```

Observe the error in the first terminal.

---

## Scenario 4 — Find Configuration File

Find:

```text
application.conf
```

Command:

```bash
find ~/linux-search-lab -name "application.conf"
```

---

# 19. Important DevOps Commands

| Use Case                        | Command                                         |
| ------------------------------- | ----------------------------------------------- |
| Search errors with line numbers | `grep -n "ERROR" application.log`               |
| Case-insensitive error search   | `grep -i "error" application.log`               |
| Count errors                    | `grep -c "ERROR" application.log`               |
| Recursive search                | `grep -rn "ERROR" /var/log/`                    |
| Find log files                  | `find /var/log -type f -name "*.log"`           |
| Find large log files            | `find /var/log -type f -size +100M 2>/dev/null` |
| Find large files anywhere       | `sudo find / -type f -size +500M 2>/dev/null`   |
| Monitor log                     | `tail -f application.log`                       |

---

# 20. 🧠 Most Important Concept

```text
                 What are you searching?
                         |
             +-----------+-----------+
             |                       |
        FILE NAME                FILE CONTENT
             |                       |
           find                    grep
             |                       |
    "Where is the file?"     "What is inside?"
```

### Example 1 — Find a file

```bash
find / -name "application.log"
```

### Example 2 — Find ERROR inside the file

```bash
grep "ERROR" application.log
```

---

# 21. 🎯 Practice Challenge — No Looking at Solutions

| #  | Challenge                                                                  |
| -- | -------------------------------------------------------------------------- |
| 1  | Display first 10 lines of `application.log`                                |
| 2  | Display last 5 lines                                                       |
| 3  | Find all `ERROR` messages                                                  |
| 4  | Find `error` ignoring case                                                 |
| 5  | Show error line numbers                                                    |
| 6  | Count number of errors                                                     |
| 7  | Search recursively for `ERROR` under `logs/`                               |
| 8  | Find all `.log` files                                                      |
| 9  | Find files larger than 100 MB                                              |
| 10 | Continuously monitor `application.log` while another terminal adds entries |

---

# ⭐ Commands to Memorize

```text
head
tail
tail -f

grep
grep -i
grep -n
grep -c
grep -r
grep -ri
grep -rn
grep -v

find
find -name
find -iname
find -type f
find -type d
find -size
```

**Next level from this lab:**

```text
grep
  ↓
pipe (|)
  ↓
awk
  ↓
sed
  ↓
sort
  ↓
uniq
  ↓
xargs
```

This is where Linux log troubleshooting becomes much more powerful.
