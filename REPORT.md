# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-09 23:42 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.94 (0.83-1.00) | 0 | 0.81 (0.73-0.93) | 0 | 1.00 | 0 | 0 | 0.86 (0.67-1.00) | 0.13 (0.00-0.40) | 0.87 (0.80-1.00) | 0 | 0.56 (0.50-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.85 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 0.78 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c3-split` | 1 | 0.83 | 0 | 0.78 | 0 | 0.00 | - | - | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.81 (0.77-0.85) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 (0.33-0.67) |
| `cheaper` | 2 | 1.00 | 0 | 0.85 (0.80-0.90) | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 0.58 (0.50-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 5.37M (3.87M-7.61M) | 67.4k (52.6k-77.9k) | 13.2 (10.3-15.2) | 0.7 (0-2) | 2.34 (1.83-3.05) |
| `c1-skills` | 1 | 9.25M | 81.4k | 15.5 | 0 | 3.39 |
| `c2-review` | 1 | 9.39M | 217.9k | 35.0 | 5 | 5.61 |
| `c3-split` | 1 | 10.68M | 232.4k | 40.0 | 6 | 6.14 |
| `final` | 2 | 9.46M (8.01M-10.92M) | 235.8k (234.0k-237.6k) | 40.5 (39.2-41.8) | 5.5 (4-7) | 5.74 (5.35-6.13) |
| `cheaper` | 2 | 6.30M (3.55M-9.04M) | 159.6k (124.3k-195.0k) | 25.1 (19.5-30.7) | 5 (4-6) | 3.40 (2.43-4.38) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 635.3k (397.8k-758.3k) | 24.6k (19.5k-30.7k) | 4.6 (3.6-5.8) | 0.3 (0-1) | 0.60 (0.48-0.74) |
| `c1-skills` | 1 | 601.8k | 16.7k | 3.2 | 0 | 0.47 |
| `c2-review` | 1 | 1.39M | 184 | 15.0 | 2 | - |
| `c3-split` | 1 | 1.64M | 206 | 15.0 | 2 | - |
| `final` | 2 | 1.34M (1.03M-1.64M) | 58.6k (53.4k-63.7k) | 10.4 (9.5-11.2) | 1 | 1.22 (1.06-1.39) |
| `cheaper` | 2 | 1.03M (441.8k-1.61M) | 23.2k (20.3k-26.1k) | 4.5 (4.1-4.8) | 0 | 0.67 (0.48-0.85) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 801.9k (602.1k-1.15M) | 17.7k (14.8k-20.7k) | 3.4 (2.9-4.1) | 0 | 0.64 (0.56-0.76) |
| `c1-skills` | 1 | 714.7k | 27.9k | 5.0 | 0 | 0.74 |
| `c2-review` | 1 | 2.09M | 98.1k | 16.7 | 4 | 1.95 |
| `c3-split` | 1 | 2.36M | 104.3k | 18.2 | 4 | 2.12 |
| `final` | 2 | 2.49M (2.00M-2.97M) | 100.5k (90.7k-110.3k) | 17.3 (15.9-18.7) | 8.5 (8-9) | 2.17 (1.93-2.42) |
| `cheaper` | 2 | 2.26M (1.84M-2.67M) | 88.0k (70.2k-105.8k) | 14.1 (11.2-17.0) | 6.5 (5-8) | 1.59 (1.39-1.79) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.06M (980.1k-1.20M) | 22.5k (20.3k-24.3k) | 5.2 (4.8-5.7) | 0 | 1.08 (1.04-1.12) |
| `c1-skills` | 1 | 641.5k | 13.9k | 3.1 | 0 | 0.71 |
| `c2-review` | 1 | 644.4k | 11.8k | 2.9 | 0 | 0.68 |
| `c3-split` | 1 | 805.9k | 13.3k | 3.6 | 0 | 0.77 |
| `final` | 2 | 716.3k (622.9k-809.6k) | 12.0k (11.6k-12.4k) | 2.9 (2.7-3.1) | 0 | 0.72 (0.69-0.75) |
| `cheaper` | 2 | 792.6k (774.8k-810.4k) | 13.8k (13.1k-14.5k) | 3.3 (3.1-3.5) | 0 | 0.78 (0.76-0.79) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 7.87M (6.98M-9.62M) | 132.2k (128.2k-135.3k) | 26.4 (25.9-26.8) | 1 (0-3) | 4.66 (4.38-5.16) |
| `c1-skills` | 1 | 11.21M | 139.8k | 26.8 | 0 | 5.31 |
| `c2-review` | 1 | 13.51M | 328.0k | 69.6 | 11 | 8.24 |
| `c3-split` | 1 | 15.48M | 350.2k | 76.8 | 12 | 9.03 |
| `final` | 2 | 14.00M (11.85M-16.15M) | 406.8k (389.6k-424.0k) | 71.1 (67.7-74.5) | 15 (13-17) | 9.85 (9.08-10.62) |
| `cheaper` | 2 | 10.37M (7.48M-13.27M) | 284.6k (264.9k-304.2k) | 47.0 (44.1-49.8) | 11.5 (11-12) | 6.43 (5.49-7.38) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 4 | 4 |
| Lesson | Pedagogy | 5 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 5 | 5 | 5 |
| Quiz | Difficulty | 5 | 5 | - | 5 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 4 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 3 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 4 | 4 | - | 5 |
| Tutor | Guardrails | 4 | - | - | 4 |
| Tutor | Personalization | 5 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.34M (1.03M-1.64M) | 58.6k (53.4k-63.7k) | 10.4 (9.5-11.2) | 1 | 1.22 (1.06-1.39) |
| `final-minus-quiz-reviewer` | 1 | 582.2k | 30.4k | 5.4 | 0 | 0.64 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on sport-climbing

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.75 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.40 |
| `final` | 1 | 0.75 | 0 | 0.70 | 0 | 0.75 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.20 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 9.51M | 98.5k | 17.5 | 9 | 3.82 |
| `final` | 1 | 13.41M | 255.3k | 43.7 | 12 | 7.47 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 867.0k | 22.4k | 4.4 | 1 | 0.67 |
| `final` | 1 | 1.54M | 55.2k | 9.9 | 1 | 1.20 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 402.9k | 8.3k | 1.6 | 0 | 0.31 |
| `final` | 1 | 1.21M | 55.1k | 9.5 | 5 | 1.12 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.12M | 17.5k | 4.2 | 0 | 0.99 |
| `final` | 1 | 464.4k | 8.2k | 1.9 | 0 | 0.52 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 11.90M | 146.6k | 27.7 | 10 | 5.79 |
| `final` | 1 | 16.62M | 373.8k | 65.0 | 18 | 10.31 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
