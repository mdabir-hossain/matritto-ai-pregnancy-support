# Accessibility QA Checklist

Use this checklist for the local fictional demo flow only. Do not enter real health data.

## Keyboard-Only Flow

- Tab reaches Ask Matritto message, Ask button, Explain Simply, Save to Timeline, Add to Visit Prep, and View sources.
- Tab reaches Timeline Edit and Delete controls.
- Timeline delete requires a second explicit confirmation action.
- Timeline edit form can be opened, edited, saved, and cancelled without a mouse.
- Visit Prep inputs, checkbox, Prepare visit button, and copy summary textarea are reachable.
- Focus is visible on buttons, links, text inputs, textareas, and source-label summaries.

## Screen-Reader Labels

- Ask Matritto message textarea has a visible label.
- Ask helper copy is connected with `aria-describedby`.
- Explain Simply button has a clear accessible name.
- Timeline edit/delete buttons include the saved concern ID in the accessible name.
- Delete confirmation group has a clear label.
- Visit Prep checkbox has a clear accessible name.
- Status messages that appear after actions use live-region behavior.

## Mobile Spacing

- Buttons are at least 44px high.
- Timeline edit/delete controls stack cleanly on narrow screens.
- Forms do not overflow at 320px width.
- Source metadata remains readable without horizontal scrolling.
- Visit Prep copy summary remains usable on small screens.

## Low-Literacy Readability

- Helper copy uses short sentences.
- Explain Simply remains easy to find.
- Urgent guidance uses direct action wording.
- Long paragraphs are avoided in answer sections.
- Visit Prep gives plain prompts for what to say out loud.

## Urgent-State Clarity

- Red-risk UI is visually clear without panic-heavy styling.
- Urgent action text remains prominent.
- "Do not wait" remains visible for reduced baby movement.
- Educational-support disclaimer remains present.
- Source labels do not expose raw chunks.

## Current QA Status

Phase 15 adds automated render/accessibility checks for:

- Ask Matritto labels and helper text.
- Visit Prep labels and checkbox.
- Timeline edit/delete button names and confirmation group.

Manual keyboard and screen-reader QA is still required before portfolio publication or production planning.
