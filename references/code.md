# Code & Architecture Rules

## Premature Abstraction
- Delete single-use helper classes, Factory/Strategy wrappers with one implementation, and speculative interfaces.
- Inline pass-through functions that only forward arguments to another function without adding logic or validation.
- Prefer plain functions and flat data structures over deep inheritance hierarchies or unnecessary design patterns.

## Defensive Bloat
- Remove redundant null, undefined, or `typeof` checks already guaranteed by the static type system or caller contract.
- Ban empty `try/catch` or `except: pass` blocks that swallow errors silently; log, rethrow, or handle a specific failure mode.
- Remove speculative fallback branches for states that cannot occur in the current system.
- Validate external boundaries (user input, network payloads, env vars), not trusted internal function calls.

## Dead & Duplicated Code
- Remove unused imports, variables, parameters, types, and unreachable branches before finishing.
- Delete commented-out code blocks; rely on version control for history.
- Extract repeated logic (>10 non-trivial lines appearing 3+ times) into a small, focused pure function.

## Dependency Restraint
- Do not add a third-party package when the standard library or an existing dependency solves the task in under 20 lines.
- Check `package.json` / `pyproject.toml` / `go.mod` before introducing overlapping utilities.

## Comment Hygiene
- Keep comments only when they explain **why** (invariants, edge cases, bug workarounds, non-obvious tradeoffs).
- Delete comments that narrate **what** the code visibly does (e.g., `// Increment counter`, `# Return result`).
- Ban ASCII box-drawing banners (`===`, `---`, `╔══`), section dividers, and emojis inside code comments.
