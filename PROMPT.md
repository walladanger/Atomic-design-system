# Build prompt: extending the Atomic design system

Copy everything below the line into a coding agent that has this repository checked out. It is written to be followed in order. Each part is self-contained, so you can also hand over one part at a time.

---

You are extending the **Atomic design system**, a provider-agnostic Windows desktop design system for AI apps. The repository already has:

- `components/`: one folder per component with a `README.md` (the rules) and a `preview.html` (the reference markup). `components/bundle.css` is the whole system's CSS.
- `tokens.json`: every token in the system (colours for light and dark, type, spacing, radii, shadows, motion).
- `packages/atomic-css`: the stylesheet, `fonts.css`, `tokens.json` and provider logos.
- `packages/atomic-react`: typed React components that render those classes.
- `templates/starter`: a Vite + React + Tauri app built on both packages.
- `screenshots/`: images of every component and screen, in light and dark.
- `NOTICE.md`: the licence and non-affiliation notice.

## Rules that apply to every part

Read these before writing any code. A part is not done until it meets all of them.

### Fidelity

1. **The existing system is the authority.** Every colour, size, radius, shadow, font and motion value comes from `tokens.json` or `bundle.css`. Never invent a value. If you need one that doesn't exist, stop and propose it as a new token, with its light and dark values and a usage note.
2. **Match the reference markup.** Before you build anything visual, open the matching `components/<Name>/preview.html` in a browser and screenshot it. Your version must be indistinguishable from it at 1× and 2× in both themes.
3. **One brand colour.** `brand` (#006AFF) is the only accent. One primary (`btn-blue`) per view.
4. **Provider-neutral.** Vendor logos always sit on the neutral disc (`.logo`). Never use a vendor's brand colour anywhere in the UI.
5. **Status grammar.** Anything that runs uses exactly five states: running, waiting for you, failed, done (unread), read. Use `StatusDot`. Don't add states.
6. **Windows shell.** The title bar is 52px with 46px-wide caption buttons on the right, and close turns #C42B1C on hover. Don't move the caption buttons to the left.
7. **Credit.** Keep `NOTICE.md` and the MIT credit to Atomic Bot. Never use Atomic Bot's own logo or name as branding. Say the system is not made, endorsed or maintained by Atomic Bot wherever you describe where it came from.

### Engineering

- TypeScript strict mode. No `any` in public APIs.
- Accessible by default: real roles (`switch`, `checkbox`, `radio`, `dialog`, `menu`), keyboard support, visible focus rings, labels on icon-only buttons. Run axe (`@axe-core/playwright`) and fix every serious or critical issue.
- No secrets in the browser. API keys live in the Tauri backend (OS keychain) or a server, never in `localStorage` or front-end code.
- Every package builds with `npm run build` and type-checks with `npm run typecheck` from the repository root.

### Verification (do this for every part)

1. Build and type-check from a clean `npm install`.
2. Drive the result in a real browser with Playwright: click every control, check keyboard use, and check the console has no errors.
3. Screenshot everything new in **light and dark** at deviceScaleFactor 2, plus a 390×844 phone view where it applies. Save them under `screenshots/<part>/` and add them to `screenshots/README.md` in the same Light | Dark table layout already used there.
4. Compare your screenshots side by side with the matching `preview.html` screenshots. Fix any difference in spacing, weight, colour or radius before moving on.
5. Open a draft pull request per part, with the screenshots in its description.

---

## Part 1: Real providers in the starter

**Goal:** the starter talks to real models without exposing keys.

1. In `templates/starter/src-tauri`, add Rust commands:
   - `save_key(provider, key)` and `delete_key(provider)`, which store keys in the OS keychain using the `keyring` crate.
   - `has_key(provider) -> bool`.
   - `chat_stream(provider, model, messages)`, which calls the provider's HTTP API with `reqwest` and streams text back to the front end over a Tauri `Channel`.
2. Support Anthropic, OpenAI, Google Gemini and OpenRouter through their HTTP APIs, and Ollama and LM Studio on localhost. Normalise every error into one of three states: no key, refused (401/403), or unreachable. Show each with `Notice` in the matching tone.
3. Give every adapter the same `Provider.stream()` signature in `src/providers.ts`. In the browser build, show "Desktop only" on providers that need a key rather than calling them.
4. Settings → Providers: each row gets a `Field` (type password) to paste a key, a Save button (`tonal`), and a `Chip` showing Connected, Needs key or Local. Follow `components/SettingsWindow/preview.html` exactly.
5. Load the model list from each provider's models endpoint, with a fallback list, and show them in the model picker grouped by provider.
6. Add per-chat token counts in the title bar subtitle, using the same format as `components/WindowFrame/preview.html` ("3 tools · 12.4k tok").
7. Update the Tauri capabilities to allow only the new commands.
8. **Done when** a real reply streams from at least one hosted and one local provider, keys survive a restart, and no key ever appears in DevTools (Network, Application or Console).

## Part 2: The rest of the starter's screens

Build the screens the design system already specifies but the starter doesn't have yet. Use the matching preview as the exact reference.

1. **First-run onboarding** (`components/Onboarding`): the indigo rail and step list, with provider choice cards. Show it only when no provider is connected. It finishes by opening a new chat.
2. **Tool cards and reasoning** (`components/ChatTurn`): render tool calls with `ToolCard` (running, done, failed, with output), the "Worked for 48s · 3 tools" summary button that collapses them, and the "Reasoning" label.
3. **Chat search** (Ctrl+K): a `Popover` over the sidebar with an `Input`, results as `MenuItem`s, and `Keycap` hints. Arrow keys move, Enter opens, Escape closes.
4. **Tooltips** on every icon button, using `Tooltip` and `Shortcut`.
5. **Tasks view**: a `List` of long-running jobs using the status grammar, reached from a "Tasks" row in the sidebar.
6. **Waiting for you**: when a tool needs approval, the chat shows `waiting` in the sidebar and an approval card with Allow (`primary`) and Deny (`neutral`).
7. **Done when** every screen matches its preview in both themes and has screenshots.

## Part 3: Tailwind preset (`packages/atomic-tailwind`)

1. Generate a Tailwind v4 theme from `tokens.json` with a build script, so there's a single source of truth. Never hand-copy values.
2. Expose the colours as CSS variables so light and dark switch automatically. Name them after the tokens (`bg-well`, `text-ink-2`, `bg-brand`, `rounded-pill`, `shadow-pop`, `font-ui`, `font-mono`).
3. Ship both a `@theme` CSS file for Tailwind v4 and a `preset.js` for Tailwind v3.
4. Write a test that fails if any token in `tokens.json` is missing from the preset.
5. Rebuild `components/Button/preview.html` and `components/Card/preview.html` with Tailwind classes only. Screenshot them next to the originals and match them pixel for pixel.

## Part 4: shadcn-style CLI (`packages/atomic-cli`)

**Goal:** `npx atomic add button` copies editable component source into a user's project, as shadcn does.

1. Add a `registry/` folder: one JSON file per component listing its files, npm dependencies and the other components it needs. Generate it from `packages/atomic-react/src` with a script.
2. CLI commands:
   - `init`: detect the framework (Vite, Next.js, Tauri), write `atomic.json` config, add `atomic-css` and the fonts.
   - `add <names…>`: copy the files, rewrite imports to the configured alias, install dependencies, and resolve the components it depends on.
   - `diff <name>`: show what changed upstream.
   - `list`: show every component.
3. Never overwrite a file the user changed without asking (`--overwrite` skips the question).
4. Test it end to end against fresh Vite and Next.js apps in a temporary folder.

## Part 5: Documentation site with Storybook (`apps/storybook`)

1. Write a story for every `atomic-react` component, with controls for every prop, and a toolbar toggle for light, dark and system.
2. Add one page per component that renders its `README.md` alongside the live story.
3. Add a "Shell" section with the full window, sidebar and chat composition from the starter.
4. Add visual regression tests (Storybook test runner plus Playwright screenshots) and fail CI on unexpected changes.
5. Deploy to GitHub Pages from a workflow on `main`.

## Part 6: Figma tokens (`tokens/figma/`)

1. Convert `tokens.json` into the W3C Design Tokens format (`.tokens.json`), with `light` and `dark` modes. It must import cleanly into Tokens Studio and into Figma Variables.
2. Add a script that checks the two files stay in sync, and run it in CI.

## Part 7: Icon package (`packages/atomic-icons`)

1. Collect every inline SVG from `components/*/preview.html`, `packages/atomic-react/src/icons.tsx` and `templates/starter/src/icons.tsx`.
2. Normalise them to a 24px grid, `currentColor`, stroke 1.7, round caps and joins, without changing how any of them look.
3. Generate a typed React component per icon, plus an SVG sprite for non-React use.
4. Add an icon gallery to Storybook. Replace the duplicated icons in the other packages with imports from this one.

## Part 8: Publishing and CI

1. Ask the repository owner which npm scope to publish under (for example `@their-name/atomic-css`), because unscoped names may be taken. Rename the packages to match. Don't publish until the owner confirms.
2. Add Changesets for versioning and changelogs.
3. Add GitHub Actions workflows:
   - on every pull request: install, build, type-check, test, run axe, and run the visual regression tests
   - on release: publish to npm with provenance, using a repository secret the owner adds (never committed)
   - Tauri builds of the starter for Windows, uploaded as release assets
4. Add a CI status badge and install instructions to the README.

## Part 9: A matching Helix starter

The Helix design system lives in the `Helix-Design-System` repository. Apply Parts 1, 2, 3 and 8 to it in the same way, using `@helix/css` and `@helix/react` and its own `components/*/preview.html` as the reference. Helix is a desktop-OS metaphor (taskbar, start menu, windows, tray), so its starter opens apps as windows rather than chats. Its fidelity rules come from its own README, not from Atomic's.

---

When you finish each part, write a short summary of:

- what you built
- what you verified, and how
- anything you couldn't do
- any decision the owner needs to make
