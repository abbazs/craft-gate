# Accessibility & Mobile Layout Rules

## Accessibility
- Use semantic HTML: `<button>` for actions, `<a href>` for navigation, `<label for>` for form inputs; ban clickable `<div>` or `<span>` elements.
- Preserve visible keyboard focus indicators (`:focus-visible`); never set `outline: none` without a high-contrast replacement ring.
- Meet WCAG AA contrast ratios: at least `4.5:1` for normal text and `3:1` for large text (18pt+/14pt+ bold) and UI borders/icons.
- Never rely on color alone to convey state; pair status colors with text, icons, or patterns.
- Ensure modals, drawers, and dropdowns support `Escape` to close and restore focus to their trigger.
- Provide meaningful `alt` text for informative images and `alt=""` for purely decorative ones.

## Mobile & Responsive Reflow
- Verify layouts reflow cleanly down to `320px–375px` width with zero horizontal overflow (`overflow-x`).
- Enforce a minimum `44x44px` tap target (including padding) for all interactive controls on touch viewports.
- Stack multi-column dashboards, forms, and side-by-side comparisons into single-column layouts on narrow screens.
- Keep body copy at `>= 16px` on mobile to prevent browser auto-zoom on form inputs and preserve readability.
- Avoid fixed-height containers that clip wrapped headings or localized text on small screens.
