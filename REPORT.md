# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 04:34 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.79 (0.73-0.85) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.44 (0.33-0.50) |
| `c1-skills` | 1 | 1.00 | 0 | 0.87 | 0 | 0.50 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 1.07 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.17 |
| `c3-split` | 1 | 0.67 | 0 | 1.10 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 2 | 0.83 | 0 | 1.31 (1.25-1.37) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 (0.17-0.33) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 702.4k (619.3k-753.2k) | 31.0k (30.2k-31.9k) | 3.2 (3.2-3.3) | 0 | 0.62 (0.61-0.63) |
| `c1-skills` | 1 | 512.8k | 25.9k | 2.6 | 0 | 0.62 |
| `c2-review` | 1 | 3.02M | 74.1k | 13.2 | 1 | 2.95 |
| `c3-split` | 1 | 4.09M | 166.1k | 27.3 | 3 | 5.71 |
| `final` | 2 | 3.09M (2.48M-3.70M) | 183.9k (182.1k-185.6k) | 29.8 (29.4-30.2) | 1 | 5.20 (4.98-5.43) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 129.3k (128.9k-129.9k) | 4.6k (4.3k-4.8k) | 0.6 | 0 | 0.16 (0.16-0.17) |
| `c1-skills` | 1 | 176.8k | 7.5k | 1.0 | 0 | 0.21 |
| `c2-review` | 1 | 2.20M | 63.8k | 12.4 | 1 | 2.21 |
| `c3-split` | 1 | 1.80M | 74.2k | 13.8 | 1 | 2.31 |
| `final` | 2 | 1.15M (958.4k-1.34M) | 32.9k (30.4k-35.5k) | 6.2 (5.8-6.5) | 0 | 1.29 (1.28-1.30) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 228.9k (196.9k-258.2k) | 6.4k (6.3k-6.5k) | 0.8 | 0 | 0.30 (0.30-0.31) |
| `c1-skills` | 1 | 260.0k | 9.3k | 1.2 | 0 | 0.34 |
| `c2-review` | 1 | 1.70M | 80.2k | 14.1 | 2 | 2.60 |
| `c3-split` | 1 | 2.33M | 75.8k | 14.1 | 2 | 2.77 |
| `final` | 2 | 1.26M (1.23M-1.28M) | 45.3k (44.4k-46.2k) | 8.3 (8.0-8.6) | 2 | 1.87 (1.86-1.87) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 534.2k (447.4k-596.1k) | 10.1k (8.9k-11.2k) | 1.7 (1.5-1.9) | 0 | 0.64 (0.61-0.66) |
| `c1-skills` | 1 | 434.7k | 7.3k | 1.2 | 0 | 0.47 |
| `c2-review` | 1 | 778.9k | 15.3k | 3.5 | 0 | 1.46 |
| `c3-split` | 1 | 984.7k | 17.9k | 4.2 | 0 | 1.69 |
| `final` | 2 | 915.8k (894.7k-936.8k) | 16.9k (16.3k-17.5k) | 4.0 (3.8-4.2) | 0 | 1.64 (1.62-1.66) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.59M (1.43M-1.68M) | 52.0k (50.3k-53.8k) | 6.3 (6.1-6.5) | 0 | 1.72 (1.69-1.75) |
| `c1-skills` | 1 | 1.38M | 50.0k | 6.0 | 0 | 1.64 |
| `c2-review` | 1 | 7.70M | 233.4k | 43.2 | 4 | 9.22 |
| `c3-split` | 1 | 9.20M | 334.0k | 59.3 | 6 | 12.48 |
| `final` | 2 | 6.41M (5.94M-6.87M) | 279.0k (278.4k-279.5k) | 48.2 (48.0-48.4) | 3 | 10.00 (9.77-10.23) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 5 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 4 | 5 | 5 |
| Quiz | Difficulty | 5 | 4 | - | 5 |
| Quiz | Coverage of the lesson's core | 3 | 2 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 5 | - | 5 |
| Quiz | Writing quality | 4 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 4 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 4 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.15M (958.4k-1.34M) | 32.9k (30.4k-35.5k) | 6.2 (5.8-6.5) | 0 | 1.29 (1.28-1.30) |
| `final-minus-quiz` | 1 | 349.2k | 16.9k | 3.4 | 0 | 0.67 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on lambda-calculus

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.75 | 0 | 0.64 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |
| `final` | 1 | 0.75 | 0 | 0.95 | 0 | 1.00 | 0 | 0 | 0.83 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 10.23M | 78.9k | 16.6 | 0 | 5.70 |
| `final` | 1 | 1.82M | 122.5k | 19.7 | 1 | 3.63 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 857.4k | 19.6k | 3.6 | 0 | 1.04 |
| `final` | 1 | 991.1k | 27.7k | 5.3 | 0 | 1.53 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 296.3k | 10.3k | 1.9 | 0 | 0.63 |
| `final` | 1 | 694.6k | 21.9k | 4.1 | 1 | 0.93 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 609.2k | 12.5k | 2.6 | 0 | 1.19 |
| `final` | 1 | 714.5k | 22.3k | 4.7 | 0 | 1.25 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 11.99M | 121.3k | 24.8 | 0 | 8.56 |
| `final` | 1 | 4.22M | 194.4k | 33.7 | 2 | 7.34 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
