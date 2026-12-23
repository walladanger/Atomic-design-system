# atomic-css

The Atomic design system as one stylesheet. It has no build step and works with any framework.

```bash
npm install atomic-css
```

```js
import "atomic-css";            // tokens, themes, tk- kit, tx- shell
import "atomic-css/fonts.css";  // optional: bundled Figtree, Inter and DM Mono
```

The theme follows the operating system. Set `data-theme="light"` or `data-theme="dark"` on `<html>` to fix it.

```html
<button class="btn btn-blue">Connect</button>
<span class="tk-chip tk-chip--green">Connected</span>
<span class="tx-sdot run"></span>
```

See the components folder at the repository root for every class and the markup it expects. For React, use `atomic-react`.

MIT. Derived from Atomic Agent by Atomic Bot. This system is not made, endorsed or maintained by Atomic Bot: see NOTICE.md. The fonts are under the SIL Open Font Licence.
