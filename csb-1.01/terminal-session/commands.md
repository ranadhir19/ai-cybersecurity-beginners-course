# CSB 1.01 Part 3 — the terminal session, command by command

Run everything inside this `terminal-session/` folder, in your course sandbox, on your own machine only. Each command is introduced by the question it answers.

## The filmed order of record

The session is one continuous real session, in this order:

```
pwd; ls; mkdir my-notes; touch my-notes/first-look.txt; ls; cd my-notes; pwd; cd ..
```

The blocks below are grouped by teaching segment, not by filmed order.

## Block 1 — where am I, what is here, moving

```
$ pwd
/home/learner/csb-1.01/terminal-session
$ ls
my-notes  practice-log.txt  practice-note.txt
$ cd my-notes
$ pwd
/home/learner/csb-1.01/terminal-session/my-notes
$ cd ..
```

## Block 2 — reading a file, making your own practice folder

Run from the terminal-session folder:

```
$ cat practice-note.txt
(text as practice-note.txt, in full)
$ mkdir my-notes
$ touch my-notes/first-look.txt
$ ls
my-notes  practice-log.txt  practice-note.txt
```

## Block 3 — searching the provided log

```
$ grep failed practice-log.txt
2026-12-01 09:02 sign-in failed for account mira.practice (wrong password)
2026-12-01 09:03 sign-in failed for account mira.practice (wrong password)
2026-12-01 09:05 sign-in failed for account mira.practice (wrong password)
$ grep changed practice-log.txt
2026-12-01 09:14 file practice-note.txt changed by account mira.practice
2026-12-01 09:21 file suppliers.csv changed by account mira.practice
```

The provided log (`practice-log.txt`) is 12 fictional lines. Verified counts: lines containing "failed" = 3; lines containing "changed" = 2; lines containing "sign-in ok" = 3. The three failed sign-ins span 09:02 to 09:05.

## Block 4 — who may read, change, or run each file

```
$ ls -l
-rw-r--r-- 1 learner practice-readers 243 Dec  1 08:50 practice-note.txt
-rw------- 1 learner practice-readers 787 Dec  1 08:50 practice-log.txt
-rw-rw-rw- 1 learner practice-readers  96 Dec  1 08:50 shared-draft.txt
```

Readings: line 1 `-rw-r--r--` — ordinary file; owner read/write; group read; others read. Line 2 `-rw-------` — ordinary file; owner read/write; group none; others none (the log's correct posture). Line 3 `-rw-rw-rw-` — ordinary file; owner read/write; group read/write; others read/write — everyone may read and change that file. All three permission strings are exactly 10 characters.

Note: `shared-draft.txt` is provided so you can see the third line's posture on a real file of your own; the listing above is the output of record for the course sandbox — your own sandbox may show different dates.

## Block 5 — who the machine thinks you are

```
$ whoami
learner
$ id
uid=1000(learner) gid=1000(learner) groups=1000(learner),27(practice-readers)
```

The `id` line above is the course sandbox account's line as specified for the sandbox image; read your own real line when you run it — the teaching point (account, number, groups) does not depend on the group name.

Sudo, when a lesson ever needs it, is borrowed owner authority on your own machine: proved by your own sign-in and recorded by the machine. Using it is an owner's task done in the open with a receipt — it does not make anyone a hacker, including on their own laptop. This session explains sudo; it never runs it.

## Block 6 — what is running, and which doors are listening

```
$ ps ax
(a trimmed still in the lesson — a trimmed document, never presented as a complete capture of any real machine)
$ ss -tln
State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
LISTEN 0      4096   127.0.0.1:631       0.0.0.0:*          users:(("cupsd",pid=812,fd=7))
```

The listening list of record is deliberately unglamorous — a local printing service listening only on this machine's own loopback address — because the lesson's point is the inventory habit, not a dramatic find. Read your own real list when you run it. An entry you cannot explain is a question, not a panic and not a proof: the first honest step is to identify which program is listening and whether anything you installed or started explains it, and to write the question down.

## Your output

The session's expected output is your own annotated terminal transcript — use `transcript-template.md` in this folder: seven command groups, each with one line in your own words on why a defender cares.
