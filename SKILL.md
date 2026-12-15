---
name: craft-gate
description: Filter out generic AI UI, copy, and architectural code slop using progressive-disclosure rules, a Direction-First UI gate, and evidence-based verification.
---

# Craft-Gate Protocol

Use this skill whenever generating, editing, or auditing UI, user-facing copy, or application code.

## 1. Mode Selection

Determine the mode from the user's request (default to `during` if building, `after` if reviewing):

- **`during` (Build Mode):** Apply relevant rules while writing code, then run the Verification Gate before responding.
- **`after` (Audit Mode):** Inspect existing files, run `scripts/slop_scan.py`, list numbered findings with file paths and line numbers, and wait for user approval before editing.

## 2. Progressive Disclosure (Load Only What Applies)

Do **not** load all reference files. Read only the file(s) matching the active task:

| Task Involves | Load Reference File |
| :--- | :--- |
| Layouts, components, styling, landing pages | `references/ui.md` |
| Application logic, refactoring, APIs, comments | `references/code.md` |
| Headlines, microcopy, docs, marketing text | `references/copy.md` |
| Forms, navigation, contrast, responsive layouts | `references/a11y-mobile.md` |

## 3. Direction-First Gate (UI Tasks Only)

Never build UI with subtractive rules alone—removing clichés without direction produces sterile wireframes.

1. Check the repo for `DESIGN.md`, a theme config, or existing CSS custom properties.
2. If visual direction exists, follow its tokens strictly.
3. If **no** direction exists, stop before writing UI code and either:
   - Derive tokens from a user-provided reference screenshot/file, **or**
   - Propose a compact **15-line `DESIGN.md`** (palette: 1 primary + 1 accent + neutrals; typography pairing; spacing scale; border/surface style; visual density) and lock it in with the user.
4. Never default to unrequested dark-mode glassmorphism, neon gradients, or generic SaaS templates.

## 4. Evidence-Based Verification Gate (Mandatory)

Do **not** output an honor-system `PASS/FAIL` checklist. Close every task with a compact **Verification Report** containing both sections below:

### A. Deterministic Scan
Run the bundled scanner on every modified or created file and paste the raw summary output:

```bash
python3 scripts/slop_scan.py <path-or-files>
```

If CSS/theme tokens were added or changed, verify foreground/background contrast pairs:

```bash
python3 scripts/slop_scan.py --contrast "#1A1A1A" "#FFFFFF"
```

### B. Evidence-Cited Manual Audit
For rules that cannot be scripted (architecture, visual hierarchy, copy tone):
- Cite **at least 2 specific `file:line` locations** inspected.
- For each location, state the concrete edit made **or** the exact reason it was left as-is.
- If zero issues were found, explicitly name the **3 highest-risk areas** inspected and why they hold up.
