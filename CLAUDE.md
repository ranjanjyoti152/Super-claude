# qwen4 — development platform

Single-file landing page for **Qwen 4** (a fictional frontier AI model: reasoning, code,
agents, 1M-token context) plus a Claude Code development-platform setup: curated skills,
lint/visual tools, and a locked design system.

## Layout

- `index.html` — the whole page. Inline CSS + vanilla JS; Google Fonts is the only external dependency.
- `tools/lint.py` — anti-slop + validity checks (12 checks, exit 1 on failure)
- `tools/screenshot.sh` — headless-Chrome captures. Headless Chrome clamps viewports to ≥500px,
  so true-mobile shots go through a 390px iframe wrapper.
- `tools/serve.sh` — static server (PORT env to override, default 8000)
- `Makefile` — `make serve | lint | shots | check`
- `.claude/skills/` — 27 installed skills (catalog below)
- `.claude/commands/` — project slash commands: `/commit`, `/commit-push-pr`, `/clean-gone`
  (from the official `commit-commands` plugin)
- `.githooks/pre-commit` — runs `tools/lint.py` on every commit; wired via `core.hooksPath`
- `.skill-research/` — fetched skill sources (research artifacts, incl. hallmark rules)
- `shots/` — generated screenshots (`make shots`, gitignored)

## Skills catalog

- **Design**: `frontend-design` (Anthropic official), `unslop` (Damir Sokolovsky, CC BY 4.0),
  `web-design-guidelines`, `writing-guidelines`, `react-best-practices` (Vercel)
- **Workflow** (obra/superpowers): `brainstorming`, `writing-plans`, `executing-plans`,
  `test-driven-development`, `systematic-debugging`, `verification-before-completion`,
  `requesting-code-review`, `receiving-code-review`, `dispatching-parallel-agents`,
  `subagent-driven-development`, `using-git-worktrees`, `finishing-a-development-branch`,
  `using-superpowers`
- **Build / test**: `webapp-testing` (Playwright), `web-artifacts-builder`, `mcp-builder`,
  `skill-creator`, `claude-api` (Anthropic)
- **Docs**: `doc-coauthoring` (Anthropic — structured doc/proposal/spec authoring)
- **Karpathy family**: `karpathy-guidelines` (multica-ai, MIT — LLM coding-pitfall behavior),
  `karpathy-llm-wiki` (Astro-Han — personal knowledge-base methodology),
  `autoresearch` (uditgoenka — goal-directed iteration loop with safety screens)

Attribution: guidance derived from `anthropics/skills`, `vercel-labs/agent-skills`,
`obra/superpowers`, `heydamir/unslop` (CC BY 4.0), `multica-ai/andrej-karpathy-skills` (MIT),
`Astro-Han/karpathy-llm-wiki`, and `uditgoenka/autoresearch`. Nutlope's `hallmark` Floor rules
were applied during the build but the skill is not installed (it depends on scripts we did
not fetch). Karpathy himself publishes no skills; the three above are community skills
derived from his observations, his LLM-wiki method, and his autoresearch repo.

## Design system — keep every edit consistent with this

- **Palette** (all via `:root` tokens; no literal hex outside the token block):
  paper `#F6F5F1`, surface `#FCFBF8`, sunken `#EDEBE3`, ink `#1C1B18`, ink-2 `#4F4C44`,
  ink-3 `#757166`, line `#DFDCD2`, line-strong `#C9C5B8`, accent cobalt `#2B4AA7`,
  accent-deep `#21398A`, good `#1E6F4A`, paper-2 `#C9C5B9`.
- **Type**: Fraunces (display) · IBM Plex Sans (body) · IBM Plex Mono (machine values:
  token counts, latencies, benchmark scores, prices — the page's signature detail).
  Scale lives in `--fs-*` tokens. No italic emphasis, no ALL-CAPS eyebrows, no gradient
  text, no arrow glyphs on links, sentence case everywhere.
- **Layout**: hairlines instead of shadows; asymmetric grids; sticky capabilities column;
  ledger pricing (no cards, no badges); radius only on controls (6px) and the transcript
  card (10px); 4px spacing grid.
- **Motion allow-list** (everything else is forbidden): one typed transcript pass on load;
  hover/focus color changes at 130ms; mobile-menu rise at 160ms. No scroll reveals, no
  count-ups, no glows, no parallax. `prefers-reduced-motion` disables all of it.
- **Anti-slop tells to keep out** (from the frontend-design skill + unslop): cream+terracotta,
  near-black+acid-accent, broadsheet hairline-everything, the SaaS-card kit (identical rounded
  cards, uniform shadows, hover-lift), template chrome (uppercase tracked eyebrows, middle-dot
  meta strings, `WORD — fragment` labels, decorative mono labels, `→` glued to links), emoji
  icons, fake logo walls, count-up stats, gradient text, glow blobs.

## Conventions

- One self-contained HTML file; no frameworks, no build step.
- After any edit: `make lint`, then `make shots` and actually look at the screenshots.
- Copy: sentence case, active voice, CTAs say exactly what happens, no exclamation marks,
  specific numbers over superlatives, curly quotes and `…` in prose.
- New skills live in `.claude/skills/<name>/`; keep the source repo's attribution lines.
- The repo has its first commit (`bcff064`); the pre-commit hook enforces `make lint`,
  verified both ways (clean passes, broken HTML blocks with exit 1). Git identity is
  auto-derived from the machine — set `git config user.name` / `user.email` explicitly
  if you want a different author.
- `.claude/settings.json` also enables `security-guidance@claude-plugins-official` at
  project scope: pattern warnings on edits, LLM diff review on Stop, commit reviewer.
  Hooks load at session start, so it is active from the next session.
- Claims about the product are fictional placeholders — swap in real material before any
  public use.