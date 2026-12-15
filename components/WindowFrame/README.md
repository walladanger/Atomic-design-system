# WindowFrame

The Windows desktop window: 52px band, caption buttons on the right. The whole Windows window. The 52px title band is `well` and doubles as the drag region (`-webkit-app-region: drag`; buttons and inputs opt out).

- **Caption buttons** sit on the right: minimise, maximise, close, each 46px wide and the full band high, as Windows draws them (`titleBarOverlay`). Hover is `hover`; close hover is the system red `#C42B1C` with white glyphs, the one non-token colour, owned by Windows.
- Keep app controls clear of them: pad the band's right side by `100vw - env(titlebar-area-width)` + 12px (fallback 138px).
- No traffic-light room on the left: the band starts at 20px, or at 272px past an open sidebar.
- The window is `well` with `sh-pop`; content sits on `paper` in a panel with a 16px top-left radius.
