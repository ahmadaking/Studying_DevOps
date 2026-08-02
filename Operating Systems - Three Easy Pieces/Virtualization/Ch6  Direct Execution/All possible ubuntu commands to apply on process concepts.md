Here is a comprehensive, organized reference of Ubuntu/Linux commands mapped to the process concepts you studied.

---

### 1. Process Creation (`Create`)

Table

|Command|Purpose|
|:--|:--|
|`./program`|Run a program directly, creating a new process|
|`bash script.sh`|Execute a script, creating a new shell process|
|`source script.sh`|Run script in the _current_ shell (no new process)|
|`exec ./program`|Replace current shell process with the program|
|`setsid ./program`|Run in a new session (new session leader process)|
|`nohup ./program &`|Run detached from terminal, immune to SIGHUP|
|`systemctl start service`|Start a systemd service (daemon process)|
|`service service start`|Legacy service start|
|`xterm -e ./program`|Launch graphical terminal with new process|
|`ssh user@host ./program`|Execute remotely, creating a process on the target host|
|`at now -f script.sh`|Schedule process creation via `at` daemon|
|`cron` entries|Schedule recurring process creation|

---

### 2. Process Destruction (`Destroy`)

Table

|Command|Purpose|
|:--|:--|
|`kill PID`|Send SIGTERM (15) to gracefully terminate|
|`kill -9 PID`|Send SIGKILL (9) — force immediate destruction|
|`kill -15 PID`|Explicit SIGTERM|
|`killall process_name`|Kill all processes by name|
|`pkill process_name`|Kill processes matching pattern|
|`pkill -9 -f "pattern"`|Force kill by full command line match|
|`kill -SIGSTOP PID`|Pause (suspend) a process|
|`kill -SIGCONT PID`|Resume a suspended process|
|`xkill`|Click-to-kill graphical applications|
|`pkill -u username`|Kill all processes belonging to a user|

---

### 3. Waiting for Processes (`Wait`)

Table

|Command|Purpose|
|:--|:--|
|`wait`|Wait for all background jobs in current shell to finish|
|`wait PID`|Wait for specific background process to finish|
|`wait -n`|Wait for next background job to finish|
|`wait -p varname`|Store PID of finished job in variable|
|`fg %1`|Bring job 1 to foreground and wait for it|
|`fg`|Bring most recent background job to foreground|
|`sleep 10 && ./program`|Wait (sleep) then execute|

---

### 4. Miscellaneous Control (Suspend / Resume / Background)

Table

|Command|Purpose|
|:--|:--|
|`Ctrl+Z`|Suspend (stop) the foreground process|
|`bg %1`|Resume job 1 in the background|
|`bg`|Resume most recent job in background|
|`fg %1`|Resume job 1 in the foreground|
|`jobs`|List all jobs in current shell|
|`jobs -l`|List jobs with their PIDs|
|`disown %1`|Remove job from shell's job table (survives logout)|
|`disown -a`|Disown all jobs|
|`disown -h %1`|Prevent SIGHUP on job but keep in job table|
|`kill -TSTP PID`|Terminal stop signal (like Ctrl+Z)|
|`kill -CONT PID`|Continue a stopped process|

---

### 5. Process Status (`Status`)

Table

|Command|Purpose|
|:--|:--|
|`ps`|Snapshot of current processes|
|`ps aux`|All processes, all users, detailed|
|`ps -ef`|Full format listing|
|`ps -eo pid,ppid,cmd,%cpu,%mem,stat`|Custom columns|
|`ps -p PID -o pid,ppid,cmd,stat`|Status of specific process|
|`top`|Interactive, real-time process viewer|
|`htop`|Enhanced interactive process viewer (install if needed)|
|`atop`|Advanced system and process monitor|
|`pidof process_name`|Get PID of running process|
|`pgrep process_name`|Find PIDs by name|
|`pgrep -l process_name`|Find PIDs with names|
|`pstree`|Show process tree (parent-child relationships)|
|`pstree -p`|Show PIDs in tree|
|`uptime`|System load averages (1, 5, 15 min)|
|`time ./program`|Measure real/user/sys time of a process|
|`/usr/bin/time -v ./program`|Detailed resource usage|
|`vmstat 1`|System-wide process, memory, CPU, I/O stats|
|`iostat -x 1`|Extended I/O statistics|
|`mpstat -P ALL 1`|Per-CPU statistics|
|`sar -u 1 10`|Historical CPU usage (install `sysstat`)|

---

### 6. Inspecting Process States (Running, Ready, Blocked, Zombie)

Table

|Command|What It Shows|
|:--|:--|
|`ps aux`|`STAT` column shows state: R (running), S (sleeping/interruptible wait = blocked), D (uninterruptible sleep = blocked I/O), T (stopped), Z (zombie), X (dead)|
|`ps -eo pid,stat,cmd`|Custom state view|
|`cat /proc/PID/status`|Detailed state: `State:`, `Pid:`, `PPid:`, `Threads:`|
|`cat /proc/PID/stat`|Raw state code in field 3|
|`cat /proc/PID/stack`|Kernel stack trace (shows why blocked)|
|`cat /proc/PID/wchan`|Wait channel (what kernel function it's blocked in)|
|`watch -n 1 'ps -eo pid,stat,cmd \| grep Z'`|Monitor zombie processes in real-time|

**State Codes in `ps`:**

- `R` = Running or runnable (on run queue)
    
- `S` = Interruptible sleep (waiting for event, e.g., I/O)
    
- `D` = Uninterruptible sleep (usually I/O)
    
- `T` = Stopped by job control signal
    
- `t` = Stopped by debugger during trace
    
- `Z` = Zombie (defunct, not reaped by parent)
    
- `X` = Dead (should never be seen)
    

---

### 7. Process Data Structures (`/proc` — The Process List)

Table

|Command|Purpose|
|:--|:--|
|`ls /proc`|List all process directories (named by PID)|
|`ls /proc/PID/`|All kernel data structures for that process|
|`cat /proc/PID/cmdline`|Command that started the process|
|`cat /proc/PID/exe`|Symbolic link to actual executable|
|`cat /proc/PID/environ`|Environment variables (null-separated)|
|`cat /proc/PID/status`|Human-readable process status|
|`cat /proc/PID/stat`|Process statistics (raw numbers)|
|`cat /proc/PID/statm`|Memory usage in pages|
|`cat /proc/PID/maps`|Memory map (address space layout)|
|`cat /proc/PID/smaps`|Detailed memory map with RSS/PSS|
|`cat /proc/PID/fd/`|Open file descriptors (I/O info)|
|`ls -la /proc/PID/fd/`|List open files with targets|
|`cat /proc/PID/fdinfo/0`|Info about specific fd (read/write counts)|
|`cat /proc/PID/io`|I/O statistics (read/write bytes)|
|`cat /proc/PID/limits`|Resource limits (ulimit values)|
|`cat /proc/PID/cgroup`|Control group membership|
|`cat /proc/PID/sched`|Scheduling statistics|
|`cat /proc/PID/task/`|Threads of the process|
|`readlink /proc/PID/cwd`|Current working directory|
|`readlink /proc/PID/root`|Root directory (affected by chroot)|

---

### 8. Resource Limits and Control

Table

|Command|Purpose|
|:--|:--|
|`ulimit -a`|Display all resource limits for current shell|
|`ulimit -u 100`|Limit max user processes|
|`ulimit -v 500000`|Limit virtual memory (KB)|
|`ulimit -t 60`|Limit CPU time (seconds)|
|`nice -n 10 ./program`|Start with lower priority (higher niceness)|
|`renice 10 -p PID`|Change priority of running process|
|`renice -n -5 -u username`|Change priority of all user's processes|
|`ionice -c 3 -p PID`|Set I/O scheduling class (idle, best-effort, real-time)|
|`cpulimit -p PID -l 50`|Limit CPU usage to 50% (install `cpulimit`)|
|`taskset -c 0,1 ./program`|Pin process to specific CPUs|
|`taskset -pc 0 PID`|Change CPU affinity of running process|
|`chrt -f -p 1 PID`|Set FIFO real-time scheduling priority|
|`chrt -r -p 1 PID`|Set round-robin real-time scheduling|
|`chrt -o -p 0 PID`|Set back to normal (other) scheduling|

---

### 9. Tracing and Debugging (Mechanism Inspection)

Table

|Command|Purpose|
|:--|:--|
|`strace -p PID`|Trace system calls of a running process|
|`strace ./program`|Trace system calls from start|
|`strace -e open,read,write ./program`|Trace specific syscalls|
|`strace -f ./program`|Trace with child processes|
|`ltrace -p PID`|Trace library calls|
|`ltrace ./program`|Trace dynamic library calls|
|`gdb -p PID`|Attach debugger to running process|
|`gdb ./program` then `run`|Debug from start|
|`perf top`|Performance profiling|
|`perf record -p PID`|Record performance data for process|
|`perf stat ./program`|Performance counters|
|`cat /proc/PID/syscall`|Current syscall being executed|

---

### 10. I/O and File Descriptors

Table

|Command|Purpose|
|:--|:--|
|`lsof -p PID`|List all open files of a process|
|`lsof -u username`|List all files opened by a user|
|`lsof -i :8080`|Find process using port 8080|
|`lsof +D /path`|List processes using files in directory|
|`fuser -v /path/file`|Find processes using a specific file|
|`fuser -k /path/file`|Kill processes using a file|
|`fuser -n tcp 8080`|Find process using TCP port|
|`ss -tlnp`|Show listening TCP sockets with processes|
|`netstat -tlnp`|Legacy socket/process listing|
|`ls -la /proc/self/fd/`|Inspect your shell's own file descriptors|

---

### 11. Process Environment and Context

Table

|Command|Purpose|
|:--|:--|
|`env`|Display environment variables|
|`env VAR=value ./program`|Run with modified environment|
|`export VAR=value`|Set variable for child processes|
|`unset VAR`|Remove variable from environment|
|`printenv PATH`|Print specific environment variable|
|`echo $$`|PID of current shell|
|`echo $PPID`|PID of parent process|
|`echo $!`|PID of last background command|
|`echo $?`|Exit code of last foreground command|
|`trap "echo done" EXIT`|Set signal handlers in shell scripts|
|`trap - EXIT`|Remove signal handler|

---

### 12. Process Trees and Relationships

Table

|Command|Purpose|
|:--|:--|
|`pstree`|Visual tree of all processes|
|`pstree -p`|With PIDs|
|`pstree -u`|Show user transitions|
|`ps -ejH`|Process tree with ASCII art|
|`ps axjf`|Forest view (tree)|
|`cat /proc/PID/stat`|Field 4 is PPID|
|`cat /proc/PID/task/PID/children`|List child processes (kernel 4.13+)|
|`fuser -v .`|Show which processes have cwd here|

---

### 13. Daemons and Long-Running Processes

Table

|Command|Purpose|
|:--|:--|
|`systemctl status service`|Check daemon status|
|`systemctl start/stop/restart service`|Control daemons|
|`systemctl enable/disable service`|Auto-start configuration|
|`journalctl -u service`|View daemon logs|
|`start-stop-daemon --start --exec /path`|Legacy daemon control|
|`daemonize ./program`|Convert program to daemon (install `daemonize`)|
|`screen -S name`|Create persistent terminal session|
|`screen -r name`|Reattach to session|
|`tmux new -s name`|Alternative to screen|
|`tmux attach -t name`|Reattach to tmux session|
|`dtach -A /tmp/socket ./program`|Minimal session persistence|

---

### 14. Batch and Scheduling

Table

|Command|Purpose|
|:--|:--|
|`atq`|List pending `at` jobs|
|`atrm 1`|Remove `at` job 1|
|`crontab -l`|List cron jobs|
|`crontab -e`|Edit cron jobs|
|`batch`|Run command when system load permits|
|`systemd-run --on-calendar="..." ./program`|systemd timer alternative|

---

### 15. Process Groups and Sessions

Table

|Command|Purpose|
|:--|:--|
|`ps -eo pid,pgid,sid,cmd`|Show PID, process group, session ID|
|`setsid ./program`|Run in new session (new SID)|
|`setpgid()`|(C API) Set process group — relevant to shell job control|
|`kill -9 -PGID`|Kill entire process group (negative PGID)|
|`kill -HUP -1`|Send SIGHUP to all processes in session|

---

### Quick Reference: The Process API in Shell

Table

| API Concept | Shell Equivalent                              |
| :---------- | :-------------------------------------------- |
| **Create**  | `./program`, `bash script.sh`, `exec program` |
| **Destroy** | `kill PID`, `killall name`, `pkill name`      |
| **Wait**    | `wait`, `fg`, `sleep`                         |
| **Suspend** | `Ctrl+Z`, `kill -STOP PID`                    |
| **Resume**  | `bg`, `fg`, `kill -CONT PID`                  |
| **Status**  | `ps`, `top`, `jobs`, `/proc/PID/status`       |