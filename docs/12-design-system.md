# Telepraxis design system

Updated 2026-12-27. The product uses one calm, high-contrast healthcare system across patient, doctor and administration surfaces. Tokens are implemented in `index.html` so the static presentation and server-backed synthetic application share the same visual rules.

## Foundations

| Area | Rule | Implemented token or behavior |
|---|---|---|
| Spacing | Use a 4px base rhythm and the named scale for layout, cards and controls | `--space-1` through `--space-8` |
| Layout | Desktop uses a 250px navigation rail and content max-widths. Tablet reduces the rail. Mobile uses the bottom tab bar and safe-area padding | `--rail`, `--topbar`, `--tabbar`, responsive breakpoints |
| Typography | Strong headings, readable body text and muted supporting copy. German labels must wrap without clipping | `--ink-strong`, `--ink-muted`, existing heading scale and `overflow-wrap` |
| Color | Teal is reserved for primary action and active navigation. Mint is supporting context. Amber indicates a pending prerequisite. Red is destructive or unsafe | `--accent`, `--accent-soft`, `--warning`, `--danger` |
| Surfaces | White cards on a pale green canvas. One elevation system for cards and one for floating operational surfaces | `--surface-0` through `--surface-3`, `--shadow-card`, `--shadow-float` |
| Shape | Small controls use 10–14px radii. Content cards use 20px. Hero surfaces use 28px | `--radius-sm` through `--radius-xl` |
| Focus | Keyboard focus is visible against every surface, including dialogs and navigation | 3px amber `:focus-visible` outline with offset |
| Motion | Enter, feedback and loading motion is subtle and disabled under reduced-motion preferences | Existing reduced-motion media query and short state transitions |

## Component rules

- Primary action appears once per task section and stays on the right or at the end of the action group on desktop. On mobile action groups become full-width stacks.
- Secondary actions keep a neutral border and never compete with the primary color.
- Destructive actions use the red treatment and require a clear confirmation for irreversible operations.
- Status pills describe system state. They are never used as decoration or as a substitute for an error message.
- Cards have a single content purpose. Operational metrics are grouped in a compact summary instead of repeated oversized cards.
- Forms use visible labels, 44px minimum touch targets, inline status text and a dedicated error or success region.
- Tables and record lists preserve a predictable first column for the record identity and a final column for the next action.
- Dialogs and bottom sheets keep the action order consistent, trap focus through native `dialog` behavior and close through Escape.
- Mobile navigation exposes the core journey. Secondary capabilities remain in the `Mehr` group and contextual work queues.

## Accessibility acceptance

- The skip link reaches `#main`.
- Navigation exposes the active item with `aria-current="page"`.
- Search, select, dialog, status and live queue content have accessible labels or roles.
- Touch targets are at least 44px high.
- No page may require horizontal scrolling at 320px CSS width.
- All meaningful status changes are visible in text and use `role="status"` where appropriate.
- Reduced-motion users receive the same information without animation.
- Sensitive actions remain role-gated in the server even when a control is hidden in the UI.

## Responsive review sizes

The acceptance suite covers 320px, 390px, 768px, 1024px and 1440px CSS widths through `tests/accessibility.py`, in addition to the existing protected layout and journey suites. The administration Integration Center adds a one-column mobile layout, two-column tablet layout and four-metric summary that collapses to two columns below 900px. The local executor currently lacks a usable Chromium binary, so the protected browser runner remains the authoritative screenshot and interaction environment for the continuation branch.

## Browser review

See [the three-role comparison](14-visual-review.md) for before and after screens. The UI bundles the Manrope variable typeface with its [OFL license](Manrope-LICENSE.txt). The live workflow checks the font response, CSS policy and browser load.
