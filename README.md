# dead-job

A local JSON queue. dead-job prints jobs whose updated time is older than the minute count you pass, plus the last error string.

```
python dead-job.py queue.json 30
```

```
a age=120 error=boom
```

Exit code is 1 when any job is older than that. Times are UTC, with a Z suffix. It does not need Redis, and it does not delete the job.

```
python test_dead-job.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): SQLite, and a claim that updates the timestamp.
