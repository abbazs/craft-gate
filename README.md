# craft-gate

A modular, low-overhead skill for AI coding agents that filters generic AI slop across UI, copy, accessibility, and code architecture—backed by a Direction-First UI gate and deterministic verification.

## Installation

Copy the `craft-gate/` folder into your agent's skills directory:

- **Project-local (standard):** `.agents/skills/craft-gate/` (or `.claude/skills/craft-gate/`, `.cursor/skills/craft-gate/`)
- **Global:** `~/.agents/skills/craft-gate/`

Make the scanner executable (optional):

```bash
chmod +x craft-gate/scripts/slop_scan.py
```

## Usage

### `during` Mode (Building)
Invoke while building a feature so the agent locks in visual direction first, loads only relevant rules, and verifies before finishing:

> "Use `craft-gate` in `during` mode to build the billing settings page."

### `after` Mode (Auditing)
Invoke on existing files to get a deterministic scan plus an evidence-cited audit before any edits are made:

> "Run `craft-gate` in `after` mode on `src/components/Pricing.tsx` and `src/lib/billing.ts`."

### Running the Scanner Directly

```bash
# Scan a directory or specific files
python3 craft-gate/scripts/slop_scan.py src/

# Verify a foreground/background hex pair against WCAG AA
python3 craft-gate/scripts/slop_scan.py --contrast "#595959" "#FFFFFF"
```
