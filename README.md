# hemocyte

Background jobs for [Blood](https://github.com/anomalyco/blood), kept in the PostgreSQL or SQLite database you already have. No extra server.

> [!WARNING]
> This is a first version, and Blood is pre-alpha. Nobody has used it in production. The PostgreSQL client relies on Blood's unaudited cryptography.

## Use it

Jobs are an enum, and a layer says how to do them. What they need, such as a mailer, goes in the layer's `needs`:

```blood
@derive(std.Json)
pub enum Task { Welcome { to: str }, Report }

pub layer Tasks: hemocyte.Handler needs { Mailer } {
    fn perform(job: hemocyte.Job) fails { hemocyte.Failed } {
        match job.read<Task>()? {
            .Welcome { to } => Mailer.send(to, "Welcome!")
            .Report => fail hemocyte.Failed { why: "not written yet" }
        }
    }
}
```

| Call | Does |
|---|---|
| `hemocyte.setup()?` | Creates the table. Run it once when you deploy |
| `hemocyte.enqueue(Task.Report)?` | Adds a job |
| `hemocyte.enqueue_in(tx, Task.Report)?` | Adds a job that exists only if your transaction commits |
| `hemocyte.enqueue(Task.Report, .{ delay_ms: 60_000, queue: "slow", max_attempts: 3 })?` | The same, with options |
| `hemocyte.Worker {}.run()?` | Works until SIGINT or SIGTERM, then lets running jobs finish |
| `hemocyte.Worker {}.drain()?` | Runs what is due and returns, for tests |
| `hemocyte.dead()?`, `retry(id)?`, `discard(id)?`, `counts()?` | Look after jobs that failed every attempt |

[`mailer/`](mailer/main.blood) is a whole program. A worker runs 5 jobs at once from one queue. Change that with `Worker { queue: "slow", concurrency: 10 }`.

## Good to know

- **A job can run more than once.** If a worker dies after the work but before saving that, another one repeats it. Make repeats harmless.
- **Failures** are tried again after 15 s, then twice as long each time, up to a day. After 10 attempts a job is dead, and kept until you retry or discard it.
- **A crash** in a handler, such as a division by zero, ends the whole worker, as everywhere in Blood. Run it under something that restarts it. Its jobs are taken again when their 60 s lease ends.
- **Clocks:** workers compare times, so the machines' clocks should agree to within a few seconds.
- Payloads and failure reasons are saved as plain text. Keep secrets out of them.
- Not there yet: cron schedules, unique jobs, priorities, and waking a worker at once. It looks for jobs every second.

## Install

hemocyte has no release yet. It needs Blood 0.0.25.

## Work on it

`sh tools/setup.sh` installs what it needs, and `sh tools/check.sh` runs every test. The database tests start real workers, kill one, and check that no job is lost.

## License

[MIT + NO ANTHROPIC (MITNA-1.0)](LICENSE), © 2026 Grais Frédéric: MIT-style terms for everyone except Anthropic, PBC and its affiliates. Using Claude or Claude Code on this project for your own purposes is allowed. Because it excludes a company, it isn't an open source license by the OSI's definition.
