# Atomic design system

Atomic design system is a Windows desktop design system for AI chat and agent apps. It keeps a soft, tactile look: pill controls on quiet wells, lifted cards, one saturated blue, and a strict status grammar. It is **provider-agnostic**: no model vendor owns its colours, copy or layout.

## Example

![Atomic design system window, light theme](screenshots/atomic-window-light.png)

![Atomic design system window, dark theme](screenshots/atomic-window-dark.png)

More in [`screenshots/`](screenshots): the settings window and the cover, in both themes.


## Starter app

`templates/starter` is a ready-to-run chat app (web and Tauri desktop) built on the packages. Run `npm install && npm run starter`. See its [README](templates/starter/README.md).

## Extending it

[`PROMPT.md`](PROMPT.md) is a detailed brief for a coding agent. It covers real providers, the remaining screens, a Tailwind preset, a shadcn-style CLI, Storybook, Figma tokens, icons, publishing and a Helix starter, all held to the same fidelity rules.

## Install as packages

Two packages live in `packages/`:

- **`atomic-css`**: the whole system as one stylesheet, with fonts, tokens and provider logos. Works with any framework.
- **`atomic-react`**: typed React components (buttons, controls, the Windows title bar and sidebar, chat turns, composer, modal) built on those classes.

See each package's README. To build locally: `npm install` then `npm run build` at the repository root.

## Principles

1. **One blue.** `brand` (#006AFF) is the only saturated hue: the primary action, focus and "running". Everything else is ink on paper.
2. **Controls are pills, badges are not.** Anything you can press uses `r-pill`; a chip that only labels uses `r-badge` (6px).
3. **Lift, don't outline.** Surfaces separate by `well` → `paper` → `lift` and soft shadows, not heavy borders. Borders are ink at 9% (`bd`).
4. **Sentence case everywhere.** No uppercase micro labels; a weight step and a quieter ink name a group.
5. **Calm motion.** 120ms for state, 180ms for panels, one easing curve. Reduced motion stops decoration; spinners keep turning, slower.

## Status grammar

| State | Mark | Token |
|---|---|---|
| Running | brand dot, pulsing, with halo | `brand`, `brand-wash-2` |
| Waiting for you | amber dot | `amber` |
| Failed | red dot | `critical` |
| Done, unread | filled brand dot | `brand` |
| Read | hollow ring | `ink-3` |

## Providers

- Show a provider by its own mark on the neutral `.logo` disc (`badge` + `badge-ring`). Never recolour a mark; never use a vendor colour for a button, chip, border, chart series or state.
- Words stay neutral: model, provider, API key, local model. Name a vendor only where the user chose it.
- Lists of providers are alphabetical or in the user's order, never ranked by vendor. Local models get the `line` chip "Local".
- Errors map to the same three states whichever provider answered.

## Windows window

- A 52px title band on `well`, which is also the drag region.
- Caption buttons (minimise, maximise, close) on the **right**, 46px wide, full band height. Close hover uses the Windows system red `#C42B1C`.
- Keep app controls clear of them with `env(titlebar-area-width)`; the band starts 20px in, or 272px past an open sidebar.
- Chords are written in full: `Ctrl`, `Alt`, `Shift`.
- The sidebar is a floating 260px panel (52px as a rail); settings opens as its own window.

## Themes and contrast

Two themes: **Paper** (light, default) and **Ink** (dark), switched with `data-theme`. Text tokens `ink`, `ink-2`, `ink-3`, `accent`, `amber-text`, `success` and `critical` reach 4.5:1 on `paper` and `lift` in both themes.

## Type

Figtree for the interface (Inter as fallback, including Cyrillic), DM Mono for paths, ids, token counts and tool output. Body 14px / 1.45 with -0.003em tracking; display -0.04em.

## Using it

Load `tokens.css`, then `components/bundle.css`. Components are CSS classes: the `tk-` kit (buttons, chips, inputs, lists, popovers, modals) and the `tx-` Windows shell (window, sidebar, chat, composer, settings, onboarding). Each component card shows the markup.

## Credits

Atomic design system is derived from the open-source desktop app of Atomic Agent (MIT licence, copyright 2026 Atomic Bot): the layout, tokens and kit come from its "Soft Tactile" stylesheet. It is an independent design system with its own mark; it is not made, endorsed or maintained by Atomic Bot. Figtree, Inter and DM Mono are under the SIL Open Font Licence (see `fonts/`). Provider marks belong to their owners and are used only to identify each provider.

## Gallery

See [screenshots/README.md](screenshots/README.md) for every component and screen in light and dark.

![](screenshots/react/react-demo-light.png)
