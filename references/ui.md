# UI & Visual Direction Rules

## Direction-First Checklist
- Require a `DESIGN.md`, existing design tokens, or a visual reference before writing new UI views.
- Limit the palette to neutrals + 1 primary + 1 accent; derive hover/disabled states from those tokens.
- Pair at most 2 font families (e.g., 1 display/UI sans + 1 mono) with a clear 4-step type hierarchy.
- Pick one surface strategy (flat + 1px hairline borders, or subtle elevation) and apply it consistently.

## Subtractive Anti-Slop Rules
- Ban sparkle (`✨`), rocket (`🚀`), brain, or magic-wand icons as generic "AI/feature" metaphors.
- Ban unrequested hype badges (`NEXT-GEN`, `AI-POWERED`, `BETA`, `NEW`) above headings.
- Ban nested card-in-card layouts (a bordered/shadowed box inside another bordered/shadowed box).
- Ban placebo controls: every button, toggle, search input, filter, and link must be wired or omitted.
- Ban unmotivated decorative gradients, glowing drop shadows, and ambient background blobs.
- Ban invented metrics, fake testimonials, made-up client logos, or placeholder `"10,000+ users"` claims.
- Ban equal-weight grids of 3–6 identical icon-cards when a structured list, table, or asymmetric layout communicates better.
- Ban generic hero sections that push primary utility below the fold in dashboards or tools.
- Keep motion functional (state feedback, 150–250ms ease-out); ban continuous floating, pulsing, or bouncing animations.
