# Atomic Starter

A ready-to-run app built on the Atomic design system. It runs in the browser, and as a native Windows desktop app through Tauri. Clone it, rename it and start building.

![Starter, light](../../screenshots/starter/starter-reply-light.png)

## What already works

- **Windows shell:** a custom 52px title bar with working minimise, maximise/restore and close in the desktop app. In the browser the caption buttons hide. Drag the title bar to move the window.
- **Chats:** new chat, select, delete (with a confirmation dialog), titles taken from the first message, and saved to `localStorage`.
- **Status grammar:** every chat shows running, failed, done-unread or read in the sidebar. A reply that finishes in the background marks its chat "done, unread".
- **Streaming replies:** a built-in Demo provider streams text locally. You can stop a reply mid-stream.
- **Provider-agnostic model picker:** every vendor sits on the neutral disc. Picking a provider that isn't connected gives a clear error instead of a silent failure.
- **Settings:** theme (System, Light, Dark, applied before first paint so nothing flashes), provider switches, and whether it's running in the browser or on the desktop.
- **Keyboard:** Enter sends, Shift+Enter adds a new line, Ctrl+N opens a new chat, Ctrl+, opens Settings, Ctrl+B toggles the sidebar.
- **Mobile:** below 720px wide the sidebar hides and the composer tightens up.

## Run it

From the repository root:

```bash
npm install
npm run starter          # builds atomic-react, then serves http://localhost:5173
```

### Desktop (Tauri)

You need Rust and the Tauri prerequisites for your OS (on Windows: Microsoft C++ Build Tools and WebView2, which Windows 11 already has). See https://tauri.app/start/prerequisites/.

```bash
cd templates/starter
npm run desktop          # native window with hot reload
npm run desktop:build    # installer in src-tauri/target/release/bundle
```

## Where things live

| File | What it does |
|---|---|
| `src/App.tsx` | The window, sidebar, thread, composer, model picker, settings and delete dialog |
| `src/store.ts` | All app state in one reducer, saved to `localStorage` |
| `src/providers.ts` | The `Provider` interface and the Demo provider. Add real ones here |
| `src/desktop.ts` | Connects the caption buttons to the native window; does nothing in a browser |
| `src-tauri/` | The Tauri shell: frameless window, window permissions, icons |

## Make it yours

1. Rename `productName` and `identifier` in `src-tauri/tauri.conf.json`, and `name` in `package.json`.
2. Replace `public/atomic-mark.svg` and run `npx tauri icon your-icon.png -o src-tauri/icons`.
3. Implement `stream()` for a real provider in `src/providers.ts`. See [`PROMPT.md`](../../PROMPT.md) (Part 1) for a step-by-step brief, including keeping API keys out of the browser.

## Before you ship

- The Demo provider is a placeholder. Don't ship a provider that sends API keys from the browser: route requests through the Tauri backend (Rust) or your own server.
- The Tauri security policy (`csp`) is off so the template runs anywhere. Set one before you release.
