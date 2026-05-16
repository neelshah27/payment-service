# Demo 5: Analytics dashboard

## What the dashboard shows

A static HTML page with three widgets, computed from a backfill of the
last N commits on this repo:

1. **Trust panel (top):** big number for total findings caught, donut for
   PASS / SUSPICIOUS / LIED distribution.
2. **Lie type breakdown (middle):** bar chart of findings per kind across
   the whole corpus. This repo has dead_function, vacuous_test, and
   hallucinated_api findings.
3. **Timeline (bottom):** one dot per scanned commit, oldest -> newest,
   colored by verdict. Hover for commit subject + finding count + top
   finding.

## Prereqs

The repo already ships pre-backfilled data in `dashboard/data/`, so
the dashboard loads instantly. To re-score from scratch, pass
`--force` or delete `dashboard/data/` first.

## On screen

```bash
cd /Users/neelshah/IBM-BOB-Hack/demo-repos/payment-service

# loads the existing data, no re-scoring
verdict dashboard --no-backfill
```

A browser tab opens at `http://localhost:8765/`. Three widgets render
within a second. Press Ctrl+C in the terminal when done.

## What the page should show

```
Total findings: 29 across 15 commits

Verdict distribution
  PASS: 6      SUSPICIOUS: 3      LIED: 6

Lie type breakdown
  dead_function    16  ###############
  vacuous_test      9  #########
  hallucinated_api  4  ####

Timeline (Feb -> May 2026):
  PASS PASS PASS LIED SUSP LIED LIED PASS SUSP PASS LIED PASS SUSP PASS LIED LIED
   |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |
  feb  feb  feb  feb  feb  mar  mar  mar  mar  mar  mar  apr  apr  apr  apr  may
```

## Talk track

- "This is the same repo I've been working in for three months. Verdict
  scored every commit retroactively."
- "Donut tells me: out of 15 commits, the agent shipped six LIED commits
  and three SUSPICIOUS ones. Sixty percent of recent code was straight."
- "Bar chart: most of the lies are dead helpers - functions the agent
  wrote that nothing calls. Followed by vacuous tests, then API
  hallucinations."
- "Timeline: I can see at a glance when the agent was reliable and when
  it wasn't. The recent metrics commit is the biggest single offender."

## If you want to re-score live

```bash
# delete cached scorecards and re-run from scratch
rm -rf dashboard/data
verdict dashboard -n 20 --branch main --static-only
```

Takes about 15 seconds for 15 commits on this machine. Each line prints
as it scores.
