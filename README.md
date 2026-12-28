# InfraForge — My DevOps Learning & Engineering Journey

This repository documents my step-by-step path from system fundamentals to production-grade DevOps infrastructure.
**Goal:** Master Linux, Networking, Git, Docker, CI/CD (Jenkins), Terraform, Ansible, Kubernetes & Observability from zero.

## Progress Log

### Phase 1: Computer Science & System Fundamentals (Completed)
- **Program vs Process:** Programs rest passively on SSD; running instances live in RAM with isolated virtual memory maps and PIDs managed by the OS Kernel.
- **User Space vs Kernel Space:** Apps run in restricted User Space and rely on System Calls (`syscall`) to access hardware safely.
- **Memory & Permissions:** Virtual memory, Swap vs OOM Killer (`137`), parent-child Environment Variable inheritance, and Linux `rwx` (`chmod 600` / `750`) permissions.
- **Sockets & Networking:** IP + Port = Socket, `127.0.0.1` (local-only) vs `0.0.0.0` (all interfaces), ephemeral client return ports, DNS, TCP vs UDP, HTTPS (TLS), SSH, and Firewalls (`Connection refused` vs `Timeout`).

### Phase 2: Linux, Command Line & Bash Scripting (Completed)
- **Terminal vs Shell:** The terminal is only the window; `bash` (or PowerShell) is the shell translating commands into Kernel syscalls.
- **Filesystem & Logs:** Navigated Linux's single-root `/` tree and inspected/filtered logs using `head`, `tail -f`, `grep -in`, `>` vs `>>`, `|`, and `2>&1`.
- **Users & Permissions:** Decoded `ls -l` strings (`drwxr-x---`), used `chmod` (`r=4, w=2, x=1`) vs `chown` (ownership), and saw why `/mnt/c/` vs Linux `ext4` (`~`) differ in WSL.
- **Processes, Packages & Disk:** Learned `ps aux`, `SIGTERM (15)` vs `SIGKILL (9)`, `systemd` (`PID 1`), `apt update` vs `upgrade`, `df -h` vs `du -sh`, `ss -tulpn`, and Cron schedules.
- **Implemented:** Built [scripts/health_check.sh](scripts/health_check.sh) with `set -eu`, command substitution `$(...)`, threshold checks, and proper `0`/`1` exit codes.

### Phase 3: Git & Version Control Internals (Completed)
- **Git's 3 Areas & Object Database:** Saw how `git add` writes SHA-1 **Blobs** (content-only, deduplicated), while `git commit` builds **Trees** (folder/filename + permissions) and **Commits** (root tree + parent hash).
- **Branches & `HEAD`:** Understood branches as lightweight 41-byte commit pointers and `HEAD` as the active position pointer.
- **Industry PR Workflow:** Practiced feature branching, Merge vs Rebase (Golden Rule: never rebase shared branches), resolving conflicts, `git fetch --prune`, and GitHub Pull Requests.

### Phase 4: Networking for DevOps (Completed)
- **Layers & CIDR:** Mapped OSI Layers 2/3/4/7 (`MAC`, `IP`, `TCP/UDP`, `HTTP`) and CIDR sizing (`2^(32 - prefix)` for `/32`, `/28`, `/24`, `/16`, `/0`).
- **Routing, NAT & Proxies:** Understood Route Tables, DHCP, VLANs, outbound-only Private Subnet security via NAT, Forward vs Reverse Proxy (`Nginx`), and Load Balancer `/health` checks + TLS Termination.
- **DNS, TLS & Debugging:** Traced the DNS resolution chain (`A`, `CNAME`, `TXT`), Asymmetric -> Symmetric TLS handshake + CA trust store, and practiced debugging with `dig`, `ss`, `curl -Iv`, and self-signed OpenSSL certificates.

### Phase 5: Docker & Containerization (Completed)
- **Container Internals:** Distinguished VMs (separate Guest OS + Kernel) from Containers (shared Host Linux Kernel isolated via **Namespaces** and limited via **cgroups**).
- **Engine, Images & Storage:** Learned Docker CLI vs `dockerd`, port mapping (`-p host:container`), `docker exec -it`, Named Volumes (`--appendonly yes` persistence across `docker compose down`) vs Bind Mounts.
- **Image Optimization & Security:** Applied layer caching (`requirements.txt` before `COPY . .`), `.dockerignore` build context filtering, Multi-Stage builds, and non-root `USER appuser`.
- **Implemented:** Built [api/](api/) FastAPI + Redis service with [api/Dockerfile](api/Dockerfile) and [compose.yml](compose.yml) using custom bridge DNS (`redis:6379`) and healthchecks (`503` on Redis failure).