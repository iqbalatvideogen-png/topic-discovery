# Worked example: next topic for a space channel

## User request

> My space channel does 12-minute videos for curious adults. Last hit was about how big the Sun really is.
> What should I make next? Give me options.

## What the skill does

1. Frame: niche = space, audience = curious adults, format = long 16:9, profile = `evergreen`.
2. Wells used: past hit (scale), misconceptions, fresh primary sources (mission pages), audience questions.
3. Evidence pass: for each of the top 10, one web search, one YouTube search, notes dated 2026-12-14.
   Where view counts were not visible, the card says "not checked".
4. Scoring with `scripts/score_topics.py candidates.csv --profile evergreen`.

## Scorecard excerpt (illustrative scores, not real demand data)

| # | Working title | Angle | Rel | Dem | Sat | Orig | Res | Story | Vis | Edu | Feas | Total | Band |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | How empty is space, really? | Scale series follow-up: shrink the Solar System to a city and walk it | 5 | 4 | 3 | 4 | 5 | 4 | 5 | 5 | 4 | 87 | strong |
| 2 | Why don't astronauts float away from the Station? | Myth-buster: they are falling, not weightless | 5 | 4 | 2 | 3 | 5 | 4 | 5 | 5 | 4 | 83 | strong |
| 3 | How do we weigh a planet? | Hidden mechanism: orbits as scales | 4 | 3 | 4 | 4 | 5 | 3 | 4 | 5 | 4 | 79 | strong |
| 4 | The loudest thing in space | Paradox: sound needs a medium, yet "sonifications" exist | 4 | 3 | 3 | 4 | 4 | 4 | 3 | 4 | 4 | 73 | viable |
| 5 | What a spacecraft sees on the way out | Journey arc using mission imagery (licence check needed) | 4 | 3 | 3 | 3 | 4 | 4 | 5 | 3 | 3 | 71 | viable |

Knocked out: "Secret signals the agencies hide" (research availability 1, speculative claims).

### Card for #1

- Angle: the viewer walks a city-sized model of the Solar System; distances become minutes of walking.
- Why now: direct follow-up to the channel's best-performing scale video (creator analytics).
- Top existing videos: several scale models exist; most are static or use a football field. We differ by
  using a walkable, timed journey and real orbital data.
- Starter primary sources: an agency planetary fact sheet; an ephemeris service for distances on a date.
- Risks: numbers depend on date (planet positions); state the date used.

## Gate question

> Which one? Reply with a number, or "compare 1 and 3".
