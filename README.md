# Topic Discovery

> Finds and scores candidate video topics (demand, saturation, originality, visual potential, feasibility).

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Strategy and research). Version 1.2.0.

Finds and scores 5-10 candidate YouTube video topics for a channel, then lets the creator pick. Scores each candidate 1-5 on audience relevance, demand, saturation, originality, research availability, story potential, visual potential, educational value and feasibility, with knockout rules and a weighted total, and writes research/topic-scorecard.md. Uses real web and YouTube searches for demand and saturation signals instead of guessing. Use when someone says "what should my next video be", "give me video ideas", "find a topic", "I don't know what to make", "is this topic worth it", "content gap", "trending topics in my niche", or "score these ideas".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/topic-discovery.git ~/.claude/skills/topic-discovery
```

Project-only install: clone into `<your-project>/.claude/skills/topic-discovery` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `topic-discovery` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the topic-discovery skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  space-channel-topics.md
scripts/
  score_topics.py
templates/
  topic-scorecard.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
