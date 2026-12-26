---
name: topic-discovery
description: "Finds and scores 5-10 candidate YouTube video topics for a channel, then lets the creator pick. Scores each candidate 1-5 on audience relevance, demand, saturation, originality, research availability, story potential, visual potential, educational value and feasibility, with knockout rules and a weighted total, and writes research/topic-scorecard.md. Uses real web and YouTube searches for demand and saturation signals instead of guessing. Use when someone says \"what should my next video be\", \"give me video ideas\", \"find a topic\", \"I don't know what to make\", \"is this topic worth it\", \"content gap\", \"trending topics in my niche\", or \"score these ideas\"."
---

# Topic Discovery

Produces a short, evidence-backed list of topics with a clear angle each, scores them with one rubric, and
stops for the creator to choose. A topic here is a question plus an angle, not a noun:
"black holes" is a subject; "why nothing escapes a black hole, but black holes still shrink" is a topic.

## When to use

- The creator needs the next video idea, or has a list and wants it ranked.
- A channel strategy exists and its 10 first-video hypotheses need scoring.
- A topic is chosen but its angle is weak ("something about inflation").

## When not to use

- The channel itself is undefined: run `channel-niche-strategy` first.
- The topic is approved and needs facts: use `deep-topic-research`.
- The angle is set and needs structure: use `story-architecture`.

## Inputs

- `channel/strategy.md` or a one-line niche + audience. If missing, ask once: niche, audience level,
  format (long / Short), and 1–3 videos they loved making or watching.
- Optional: seed ideas, competitor channels, the creator's analytics (top videos, search terms).
- Today's date (for timeliness and "as of" notes).

## Workflow

1. **Frame.** Restate niche, audience, format and pillar. Pick the weight profile: `evergreen` (default),
   `news`, or `shorts` (see Method).
2. **Generate 15–25 raw ideas** from these wells, at least 3 wells used:
   - Audience questions: search autocomplete style queries, Q&A sites, comment sections of top videos.
   - Gaps: popular videos whose comments ask "but why..." or point out errors.
   - Fresh primary sources: new papers, reports, datasets, releases, anniversaries (check dates).
   - Misconceptions in the niche (`story-architecture` myth-buster arc).
   - The creator's own expertise and past top performers.
3. **Evidence pass** on the 10 strongest. For each, run 1–2 web searches and 1 YouTube search. Record:
   top 3 existing videos (title, channel, approx. views, age), whether they answer the question well, and
   2 candidate primary sources. Never invent view counts; write "not checked" if unavailable.
4. **Score** each with the rubric (1–5 per criterion, one-line reason each). Apply knockouts. Compute the
   weighted total with `python3 scripts/score_topics.py candidates.csv --profile evergreen`, or by hand.
5. **Shortlist 5–10** into `research/topic-scorecard.md` (`templates/topic-scorecard.md`), sorted by total,
   each with: working title, angle in one sentence, why now, top competitor and how we differ, risks, and
   a draft opener: one sentence "The viewer sees [object] do [action] in [place], revealing [idea]" for the
   first 3.5 s. A candidate with no possible opener scores visual potential ≤ 2.
6. **Gate (topic).** Ask: "Which one? Reply with a number, or 'compare 2 and 5'." Do not start research
   before the pick. Record the choice in `brief.md` `## Decisions`.
7. **Hand-off.** Write the chosen topic's central question draft and the 2 primary sources into the
   scorecard footer for `deep-topic-research`.

## Method

### Rubric (score 1–5)

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Audience relevance | off-pillar | adjacent | core pillar question |
| Demand | no search/interest signal | steady niche interest | strong recurring searches or many recent views on similar videos |
| Saturation (inverted) | 10+ strong recent videos say the same | some coverage, gaps exist | little or weak coverage |
| Originality | same angle as top results | new example or format | new angle, data or synthesis nobody showed |
| Research availability | no primary sources | secondary sources only | primary sources, data, papers, docs available |
| Story potential | list of facts | some tension | clear mystery, conflict or surprise |
| Visual potential | talking points only | diagrams possible | the idea is a picture (motion, scale, process, map); you can already name its 3.5 s opener (paradox, divergence, myth redaction, scale shock, chokepoint zoom, cold open) |
| Educational value | trivia | useful context | viewer gains a lasting model or skill |
| Feasibility | needs footage/expertise we lack | doable with effort | fits budget, tools and deadline |

### Weight profiles (sum 100)

| Criterion | evergreen | news | shorts |
|---|---|---|---|
| Audience relevance | 15 | 15 | 10 |
| Demand | 15 | 20 | 15 |
| Saturation | 10 | 5 | 10 |
| Originality | 10 | 10 | 10 |
| Research availability | 10 | 20 | 5 |
| Story potential | 10 | 10 | 15 |
| Visual potential | 10 | 5 | 20 |
| Educational value | 10 | 10 | 5 |
| Feasibility | 10 | 5 | 10 |

Total = Σ weight × score / 5 (0–100). Bands: ≥ 75 strong, 60–74 viable, < 60 park it.

### Knockouts (reject regardless of total)

- Research availability ≤ 2 (we cannot verify it).
- Feasibility = 1.
- News profile: fewer than 2 independent credible sources exist today.
- Topic requires medical, legal or financial advice to individuals.
- Topic depends on footage or likenesses we have no right to use.

### Angle patterns (turn subjects into topics)

| Pattern | Shape |
|---|---|
| Hidden mechanism | "How X actually works (it's not Y)" |
| Paradox | "Why X happens even though Y" |
| Scale | "How big / fast / old is X, really" |
| Origin | "Where X came from and why it stuck" |
| Counterfactual | "What would happen if X" (label as thought experiment) |
| Build-along | "Build X from zero in N minutes" |
| Myth-buster | "Everyone says X. The evidence says Y." |
| Comparison | "X vs Y: what actually differs" |

### Demand and saturation signals (honest use)

- Use what you can observe: search suggestions, number and age of relevant videos, view counts shown on
  results, recent news volume, forum questions. Note the date checked.
- Absence of evidence is "unknown", not "low". Score 3 and mark `unverified` instead of guessing.
- A topic with many old, weak videos is an opportunity (score saturation 3–4), not a saturated topic.

## Quality checklist

- [ ] 5–10 candidates, each a question + angle, not a bare noun.
- [ ] Every score has a one-line reason; demand/saturation reasons cite what was checked and when.
- [ ] Knockouts applied and listed.
- [ ] Top competitor named for each candidate, with how we differ.
- [ ] Weighted totals computed with the declared profile.
- [ ] The creator picked; decision recorded.

## Common mistakes

- Ranking by gut, then back-filling scores. Score first.
- Inventing search volumes or view counts. Write "not checked".
- Choosing a topic with no primary sources because it "will do numbers".
- Ten variants of the same idea. Cover at least 3 pillars or angle patterns.
- Topics that can only be shown as text cards ("10 facts about X"). They fail the two-second no-text test before production starts.

## Troubleshooting

| Symptom | Fix |
|---|---|
| All candidates score < 60 | Change the well: go to fresh primary sources or misconceptions. |
| Two tie at the top | Pick the one with higher research availability; schedule the other next. |
| Creator loves a low scorer | Fix its weak criteria (new angle, new visual), rescore once, then respect their choice. |
| Web search unavailable | Score demand/saturation 3 marked `unverified`; say so in the scorecard. |

## Works with

Receives from `channel-niche-strategy` and `video-explainer`. Hands off to `deep-topic-research`
(chosen topic + starter sources) and `story-architecture` (angle). Niche playbooks
(`math-channel-playbook`, `global-news-playbook`, `space-astronomy-playbook`, etc.) supply topic wells.
`youtube-publishing-kit` reuses the working titles.
