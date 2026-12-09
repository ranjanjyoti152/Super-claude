# Super-claude

A landing page for **Qwen 4** — a fictional frontier AI model (reasoning, code, agents,
1M-token context) — built with Claude Code, and the **development platform** it was built
with: 27 curated skills, project slash commands, lint + visual tools, a git pre-commit
gate, and the official security-guidance plugin.

The page itself is one self-contained `index.html` (inline CSS + vanilla JS, Google Fonts
as the only external dependency). Its design is a *printed model card*: paper, ink,
hairlines, one cobalt accent — deliberately the opposite of the default "AI-generated
SaaS" look.

![Desktop hero](docs/screenshots/desktop-hero.png)

*Hero: asymmetric split. Fraunces headline left; on the right the page's one orchestrated
motion — a live transcript of the model doing real work (read 214 files → plan → code →
`41 passed in 6.2s`), typed once on load, instant under `prefers-reduced-motion`.*

![Desktop, full page](docs/screenshots/desktop-full.png)

*Full page: sticky nav → hero → capabilities spec-sheet → benchmark table → pricing
ledger → quotes → FAQ → inverted ink CTA → footer.*

![Mobile, 390px](docs/screenshots/mobile-390.png)

*True 390px mobile: everything stacks, burger menu, zero horizontal overflow.*

![CTA band and footer](docs/screenshots/cta-footer.png)

*The CTA band inverts to ink for the page's one bold moment; signup confirmation keeps
the button's verb ("Create free account" → "Account created").*

---

## How this was built

### Phase 0 — the v1 page was AI slop

The first draft hit roughly fourteen catalogued tells of generated web design: near-black
background with a purple→cyan gradient accent, gradient-filled headline text, ALL-CAPS
tracked eyebrows above every section, `→` arrows glued to buttons, emoji icons in tinted
rounded squares, three identical hover-lift feature cards, a fake unicode logo wall,
count-up stats, a hand-drawn macOS window, radial glow blobs, blur-glass nav, and
fade-slide reveals on every section. It read as templated because it was.

### Phase 1 — research: find the anti-slop skills

Claude Code skills that explicitly fight this look were researched on GitHub and
installed into `.claude/skills/`:

- **`frontend-design`** (Anthropic, official) — the canonical source: five clusters of
  AI-generated design and the typographic tells that give a page away.
- **`unslop`** (Damir Sokolovsky, CC BY 4.0) — a nine-pass redline process (spacing →
  color → icons → copy → type → layout → details → visuals → motion) and the
  "direction from the product itself" framework.
- **`hallmark`** (Nutlope) — non-negotiable "Floor" rules (token-everything, no
  `transition: all`, no invented logo walls, focus-visible everywhere). Applied during
  the build; the skill itself wasn't installed because it depends on scripts not shipped
  with its markdown.
- **Vercel Web Interface Guidelines** — accessibility, focus, form, and typography rules.

Full corpus kept in `.skill-research/` for provenance.

### Phase 2 — audit and direction

The old page was audited against every tell; then a direction was derived from the
product, not from trends (unslop's framework):

- **Product** — frontier AI model for developers; the page's job is issuing an API key.
- **Character** — precise, printed, quietly confident.
- **World** — a beautifully typeset model card / specimen book: warm paper, ink,
  hairlines, monospace transcripts, deep cobalt.
- **Moments** — the live transcript hero; the benchmark table with thin cobalt bars.
- **Signature** — monospace "machine truth": every token count, latency, score and price
  set in tabular IBM Plex Mono.

Tokens: paper `#F6F5F1` · surface `#FCFBF8` · ink `#1C1B18` · cobalt `#2B4AA7` ·
hairlines instead of shadows · Fraunces display / IBM Plex Sans body / IBM Plex Mono for
machine values · a motion allow-list of exactly three things (typed transcript on load,
hover/focus color changes, mobile-menu rise). Everything else forbidden.

### Phase 3 — build and verify

- 12-point anti-slop + validity lint (`tools/lint.py`): emoji/arrows, uppercase
  eyebrows, gradients/glows/shadows, `transition: all`, external deps, hype words,
  italics, token discipline, HTML tag balance, a11y floor.
- Visual verification with headless Chrome (`tools/screenshot.sh`). Two discoveries
  baked into the tool: headless Chrome clamps viewports to ≥500px (true-mobile shots go
  through a 390px iframe wrapper), and it aborts occasionally under load (fresh
  `--user-data-dir` + 3 retries per capture).
- Two critique rounds applied: the hero headline re-broke into a clean two-line split,
  and an orphaned transcript line was shortened.

### Phase 4 — turn the project into a development platform

- **27 skills** installed and attributed (design, workflow, build/test, Karpathy family).
- **Slash commands** from the official `commit-commands` plugin: `/commit`,
  `/commit-push-pr`, `/clean-gone`.
- **Tools**: `make lint | shots | serve | check`.
- **Git foundation**: repo initialized, `.gitignore`, `.editorconfig`, and a
  `.githooks/pre-commit` gate that runs the lint on every commit — verified both ways
  (clean tree passes; deliberately broken HTML blocks the commit with exit 1).
- **`security-guidance`** plugin (official marketplace) enabled at project scope:
  pattern warnings on edits, LLM diff review on Stop, commit reviewer.

---

## Design system (summary)

| Token | Value | Role |
|---|---|---|
| `--paper` | `#F6F5F1` | page background |
| `--surface` | `#FCFBF8` | raised card / transcript |
| `--sunken` | `#EDEBE3` | code strips, table tracks |
| `--ink` | `#1C1B18` | primary text, solid buttons, CTA band |
| `--ink-2` / `--ink-3` | `#4F4C44` / `#757166` | secondary / muted text |
| `--line` / `--line-strong` | `#DFDCD2` / `#C9C5B8` | hairlines |
| `--accent` | `#2B4AA7` | cobalt — links, bars, bullets, caret |
| `--good` | `#1E6F4A` | passing-test line only |

Type: **Fraunces** (display) · **IBM Plex Sans** (body) · **IBM Plex Mono** (machine
values). Scale in `--fs-*` tokens; sentence case everywhere; no italic emphasis, no
ALL-CAPS eyebrows, no gradient text, no arrows on links. Layout: hairlines instead of
shadows, asymmetric grids, radius only on controls (6px) and the transcript card (10px),
4px spacing grid. Motion: the three-item allow-list above; `prefers-reduced-motion`
disables all of it.

Full conventions in [`CLAUDE.md`](CLAUDE.md).

## Skills and tools

| Group | Skills |
|---|---|
| Design | `frontend-design`, `unslop`, `web-design-guidelines`, `writing-guidelines`, `react-best-practices` |
| Workflow | `brainstorming`, `writing-plans`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, `dispatching-parallel-agents`, `subagent-driven-development`, `using-git-worktrees`, `finishing-a-development-branch`, `using-superpowers` |
| Build / test | `webapp-testing`, `web-artifacts-builder`, `mcp-builder`, `skill-creator`, `claude-api` |
| Docs | `doc-coauthoring` |
| Karpathy | `karpathy-guidelines`, `karpathy-llm-wiki`, `autoresearch` |

Tools: `tools/lint.py` (12 checks) · `tools/screenshot.sh` (desktop + true-mobile
captures) · `tools/serve.sh` · `Makefile` (`serve` / `lint` / `shots` / `check`) ·
`.githooks/pre-commit` · `.claude/commands/` (`/commit`, `/commit-push-pr`,
`/clean-gone`) · `security-guidance` plugin (project scope).

## Run it

```sh
open index.html     # or:
make serve          # http://localhost:8000
make lint           # 12-point anti-slop + validity gate
make shots          # screenshots into shots/ (gitignored)
make check          # lint + shots — the ritual after every edit
```

## Apply this setup to any project

[`docs/BOOTSTRAP-PROMPT.md`](docs/BOOTSTRAP-PROMPT.md) is one copy-paste prompt that
recreates this whole platform in any Claude Code project:

1. It bootstraps the platform files — cloning this repo (skills, commands, tools,
   Makefile, hooks, docs) or, without network, installing the 27 skills from their
   source repos.
2. It lays the git foundation: repo init, your commit identity (it asks, never guesses),
   and the pre-commit lint gate — tested both directions.
3. It applies the design system and the forbidden-tells list, grounding every choice in
   the target product's own world before a line is written.
4. It runs the verification ritual (`make lint`, screenshots actually looked at) and
   writes the project-journal README.
5. It asks before enabling the security plugin or pushing anywhere.

To use: open any project in Claude Code and paste the prompt — or, from a clone of this
repo, say "follow `docs/BOOTSTRAP-PROMPT.md`". The session finishes by reporting what it
installed, what it verified, and what it waived, with reasons.

## Notes

- **Qwen 4 is fictional.** Product claims, benchmarks, prices, and quotes are plausible
  placeholders — swap in real material before any public use.
- Attribution: design guidance derived from `anthropics/skills`,
  `vercel-labs/agent-skills`, `obra/superpowers`, `heydamir/unslop` (CC BY 4.0),
  `multica-ai/andrej-karpathy-skills` (MIT), `Astro-Han/karpathy-llm-wiki`,
  `uditgoenka/autoresearch`; Nutlope's `hallmark` Floor rules applied but not installed.
  Karpathy publishes no skills himself; the three installed are community skills derived
  from his observations, his LLM-wiki method, and his autoresearch repo.