# atomic-react

React components for the Atomic design system. They render the classes from `atomic-css`, so the two packages always match.

```bash
npm install atomic-css atomic-react
```

```tsx
import "atomic-css";
import "atomic-css/fonts.css";
import { Window, TitleBar, WindowBody, Sidebar, SidebarRow, Content, Button } from "atomic-react";

<Window>
  <TitleBar title="My app" onClose={() => window.close()} />
  <WindowBody>
    <Sidebar>
      <SidebarRow status="running" active>Refactor the provider layer</SidebarRow>
      <SidebarRow status="waiting">Approve file writes</SidebarRow>
    </Sidebar>
    <Content><Button variant="primary">Connect</Button></Content>
  </WindowBody>
</Window>
```

![Demo](../../screenshots/atomic-react-demo.png)

## Components

| Group | Components |
|---|---|
| Actions | `Button` (primary, ink, tonal, neutral, ghost, danger, danger-fill; xs to lg; `loading`), `IconButton` |
| Labels | `Chip`, `Keycap`, `Shortcut` ("Ctrl+K") |
| Status | `StatusDot` (running, waiting, failed, done, read), `Dot`, `Spinner` |
| Controls | `Switch`, `Checkbox`, `Radio`, `Segmented`, `Progress`, `Field` |
| Surfaces | `Card`, `Notice`, `List`, `ListItem`, `SettingRow`, `EmptyState` |
| Overlays | `Modal` (Escape and scrim close it), `Popover`, `MenuItem`, `MenuSeparator`, `Tooltip` |
| Providers | `ProviderMark`: a vendor logo on the neutral disc. Logos ship in `atomic-css/providers/` |
| Windows shell | `Window`, `TitleBar` (draggable, caption buttons on the right), `WindowBody`, `Sidebar`, `Workspace`, `SidebarGroup`, `SidebarRow`, `Content` |
| Chat | `Thread`, `UserTurn`, `AssistantTurn`, `ToolCard`, `Composer` (Enter sends), `ComposerChip` |
| Theme | `applyTheme("light" \| "dark" \| "system")` |

Every component passes extra props (`className`, `aria-*`, handlers) through to its element. Controls are controlled: pass `checked` / `value` and an `onChange`.

`TitleBar` marks itself as a drag region for Electron (`-webkit-app-region`) and Tauri (`data-tauri-drag-region`). Wire `onMinimise`, `onMaximise` and `onClose` to your window API, or pass `hideCaption` in a browser.

MIT. Derived from Atomic Agent by Atomic Bot. This system is not made, endorsed or maintained by Atomic Bot: see NOTICE.md.
