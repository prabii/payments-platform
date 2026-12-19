# payments-platform

Demo service repo for **WhyTrace AI** (HackDev 4.0). The company and data are made up; the
repo, its pull requests and WhyTrace's checks on them are real.

- `docs/adr/`: the team's architecture decisions (ADRs).
- `docs/requirements/`: compliance requirements the services must meet.
- `services/`: the code those decisions govern.

## How WhyTrace uses this repo

1. WhyTrace reads every ADR in `docs/adr/`.
2. When a pull request is opened or updated, WhyTrace's agents compare the diff with the team's
   active decisions and requirements. Every claim must quote the diff or the decision, and the
   critic rejects anything it cannot find.
3. The verdict is posted as a comment on the pull request.
4. When a decision owner approves a change to a decision in WhyTrace, it is published to the
   Hindsight coding-agent bank `coding-agent::payments-platform`, so Claude Code, Codex and Cursor
   working in this repo learn it before their next prompt.

Try it: open a pull request that changes `PERMISSION_CACHE_TTL_SECONDS` in
`services/authz/permission_cache.py`.
