# Bootstrap prompt

One copy-paste prompt that recreates the whole Super-claude setup (platform + skills +
anti-slop landing page + verification ritual) in any fresh Claude Code session.
Hand it to Claude as-is; fill the `<>` blanks or let Claude ask.

---

You are setting this project up as a "Super-claude" development platform: an
anti-AI-slop landing page plus a full Claude Code toolkit. Work through the steps in
order and verify each one before moving on. Ask me for anything missing instead of
guessing.

1. BOOTSTRAP THE PLATFORM FILES
   - If you are already inside a clone of the reference repo (or the platform files are
     present in the working tree), copy from there instead of cloning.
   - Otherwise clone the public reference repo:
     `git clone --depth 1 https://github.com/ranjanjyoti152/Super-claude.git /tmp/super-claude`
   - Copy into this project: `.claude/skills/` (every skill), `.claude/commands/`,
     `tools/`, `Makefile`, `.githooks/`, `.editorconfig`, `.gitignore`, `docs/`, and
     `CLAUDE.md` (keep it as the design-system reference). Merge
     `.claude/settings.json` into any existing one; never overwrite my permissions.
   - If the clone fails, install the skills manually into `.claude/skills/<name>/` from:
     `anthropics/skills` (frontend-design, claude-api, webapp-testing, mcp-builder,
     skill-creator, web-artifacts-builder, doc-coauthoring),
     `vercel-labs/agent-skills` (react-best-practices, web-design-guidelines,
     writing-guidelines),
     `obra/superpowers` (brainstorming, writing-plans, executing-plans,
     test-driven-development, systematic-debugging, verification-before-completion,
     requesting-code-review, receiving-code-review, dispatching-parallel-agents,
     subagent-driven-development, using-git-worktrees, finishing-a-development-branch,
     using-superpowers),
     `multica-ai/andrej-karpathy-skills` (skills/karpathy-guidelines),
     `Astro-Han/karpathy-llm-wiki`, `uditgoenka/autoresearch`, and
     `heydamir/unslop` (its SKILL.md raw markdown becomes `.claude/skills/unslop/`).
     Keep every source repo's attribution lines.

2. GIT FOUNDATION
   - `git init` if this isn't a repo yet. Set repo-local `user.name` / `user.email`
     from the identity I give you; ask if I haven't.
   - `git config core.hooksPath .githooks` and make `pre-commit` executable
     (it runs `tools/lint.py`).
   - Test the hook both ways: a clean tree commits; a deliberately broken
     `index.html` blocks the commit with exit 1. Restore afterwards.

3. DESIGN RULES FOR THE LANDING PAGE
   - Read the design system in `CLAUDE.md` and follow it exactly: paper/ink/cobalt
     palette tokens, Fraunces display + IBM Plex Sans body + IBM Plex Mono for machine
     values, hairlines instead of shadows, 4px spacing grid, the three-item motion
     allow-list, `prefers-reduced-motion` respected.
   - FORBIDDEN AI-slop tells: gradient-filled text, ALL-CAPS tracked eyebrows, arrows
     glued to links/buttons, emoji icons, glow blobs, identical rounded card grids with
     hover-lift, count-up stats, fake logo walls, fade-slide reveals on every section,
     purple-to-cyan gradients, near-black-plus-acid-accent, cream-plus-terracotta.
   - Ground the design in the product: before building, state the product's world
     (its materials and vernacular), its ONE signature element, and its ONE
     orchestrated motion. If I haven't told you the product name, audience, and the
     page's single goal, ask first.
   - Build it as a single self-contained `index.html`: inline CSS + vanilla JS, Google
     Fonts the only external dependency.

4. VERIFY
   - `make lint` must pass every check.
   - `make shots`, then actually LOOK at the screenshots (desktop hero, full page,
     true-390 mobile) and fix what looks wrong. Repeat until clean.
   - Open the finished page for me.

5. DOCUMENT
   - Write `README.md` as a project journal: what was built, how (phase by phase), the
     prompts used verbatim, screenshots with captions, the skills/tools catalog, the
     design-system summary, verification results, and attributions.
   - Keep `CLAUDE.md` current (skill count, conventions, design tokens).

6. OPTIONAL — ASK ME FIRST
   - Enable the official security plugin at project scope:
     `claude plugin install security-guidance@claude-plugins-official --scope project -y`
   - Push to GitHub only when I give you the remote URL and the commit identity.

Finish by printing: skills installed, lint result, screenshot paths, and anything you
skipped or waived, with the reason.