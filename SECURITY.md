# Security

## Report a problem

Please report it privately, not in a public issue: open the [Security tab](https://github.com/Fred-grais/hemocyte/security), then choose **Report a vulnerability**. If you don't see that button, open an issue that only asks for a private contact, without details.

Say which commit and which database you use, what you did and what happened. Never include a real database address or password, or the content of real jobs.

This is an early project looked after by one person, so there is no promised response time. Fixes go to `main`, the only supported version.

## What counts

- the content of a job, or a queue's name, can change the SQL that runs
- a job is lost, or marked as done when it wasn't
- a job added in a transaction that rolled back still runs
- a worker that lost its job to another one can still change that job's state
- a database address or password appears in the output or in an error message

These are expected, and not problems:

- **A job runs more than once.** A worker can die after the work, but before saving that it's done.
- **Jobs can be read in the database.** Jobs and failure reasons are saved as plain text, and reasons are also written to the worker's log. Keep secrets out of both.
- **Whoever can write to the `hemocyte_jobs` table can add jobs,** and workers will run them. Give that right only to programs you trust.

## Known risk

Blood is pre-alpha, and its cryptography and TLS are unaudited. The PostgreSQL client relies on them. Report problems in Blood itself to [its own project](https://github.com/anomalyco/blood).
