import os,shutil,json,datetime
SP='/tmp/claude-0/-home-user-Helix/a1dbf952-031d-5cbe-964e-9e23a5513dfa/scratchpad'
P=SP+'/tactile-ds/project'; A=SP+'/atomic-src'
def w(p,s):
    os.makedirs(os.path.dirname(P+'/'+p),exist_ok=True); open(P+'/'+p,'w').write(s)
# fonts
os.makedirs(P+'/fonts',exist_ok=True)
for f in ['Figtree-var-latin.woff2','Figtree-var-latin-ext.woff2','DMMono-400-latin.woff2','DMMono-500-latin.woff2','Inter-400-latin.woff2','Inter-500-latin.woff2','Inter-600-latin.woff2','Inter-400-cyrillic.woff2','Figtree-OFL.txt','DMMono-OFL.txt','Inter-OFL.txt']:
    shutil.copy(f'{A}/fonts/{f}',P+'/fonts/'+f)
# logo (original)
LOGO='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><rect width="64" height="64" rx="18" fill="#101112"/><rect x="14" y="16" width="36" height="12" rx="6" fill="#ffffff"/><rect x="14" y="36" width="22" height="12" rx="6" fill="#ffffff" opacity=".55"/><circle cx="44" cy="42" r="6" fill="#006aff"/></svg>'''
LOGOW='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 64" width="220" height="64"><rect width="64" height="64" rx="18" fill="#101112"/><rect x="14" y="16" width="36" height="12" rx="6" fill="#ffffff"/><rect x="14" y="36" width="22" height="12" rx="6" fill="#ffffff" opacity=".55"/><circle cx="44" cy="42" r="6" fill="#006aff"/><text x="80" y="43" font-family="Figtree, Inter, system-ui, sans-serif" font-size="30" font-weight="600" letter-spacing="-1.2" fill="#101112">Atomic</text></svg>'''
w('assets/Brand/atomic-mark.svg',LOGO); w('assets/Brand/atomic-wordmark.svg',LOGOW)
w('assets/Brand/README.md','# Brand\n\nThe Atomic design system mark: two keys on an ink tile, and one brand-blue dot for "something is happening". Use the mark at 22px or larger. On dark grounds the ink tile stays; never recolour the dot.\n')
PROV=[('anthropic','Anthropic'),('openai','OpenAI'),('gemini-color','Google Gemini'),('xai','xAI'),('mistral-color','Mistral'),('deepseek-color','DeepSeek'),('groq','Groq'),('ollama','Ollama'),('openrouter','OpenRouter'),('meta-color','Meta Llama'),('qwen-color','Qwen'),('lmstudio','LM Studio')]
for f,_ in PROV: shutil.copy(f'{A}/logos/{f}.svg',P+f'/assets/Providers/{f}.svg')
w('assets/Providers/README.md','# Providers\n\nVendor marks, shown only inside the neutral `.logo` disc (the `badge` token with a `badge-ring`). Single-ink marks (Anthropic, OpenAI, xAI, Groq, Ollama, OpenRouter, LM Studio) are black ink. Never recolour a mark, never use a vendor colour anywhere else in the UI. Marks belong to their owners and identify the provider only.\n')
def mark(f,cls='logo'): return f'<span class="{cls}"><img src="../../assets/Providers/{f}.svg" alt=""></span>'
I={ # small inline icons (lucide-like, stroke)
'plus':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
'search':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
'gear':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
'side':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M9 4v16"/></svg>',
'up':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
'chev':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>',
'clip':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m21 11-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 7"/></svg>',
'copy':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
'redo':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5"/></svg>',
'term':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m5 8 4 4-4 4M12 16h7"/></svg>',
'info':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h0"/></svg>',
'check':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>',
'trash':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>',
'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M12 17v5M8 3h8l-1 6 3 4H6l3-4z"/></svg>',
'key':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/></svg>',
}
MIN='<svg viewBox="0 0 10 10"><path d="M0 5h10" stroke="currentColor" stroke-width="1"/></svg>'
MAX='<svg viewBox="0 0 10 10"><rect x=".5" y=".5" width="9" height="9" fill="none" stroke="currentColor" stroke-width="1"/></svg>'
CLS='<svg viewBox="0 0 10 10"><path d="M0 0l10 10M10 0 0 10" stroke="currentColor" stroke-width="1"/></svg>'
CAPTION=f'<div class="tx-caption"><button aria-label="Minimise">{MIN}</button><button aria-label="Maximise">{MAX}</button><button class="close" aria-label="Close">{CLS}</button></div>'
MARKIMG='<img class="m" src="../../assets/Brand/atomic-mark.svg" alt="">'
def prev(group,h,body,sub=''):
    s=f' subtitle="{sub}"' if sub else ''
    return f'<!-- @dsCard group="{group}" height={h}{s} -->\n<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>\n{body}\n<script>document.querySelectorAll("[data-toggle]").forEach(function(b){{b.addEventListener("click",function(){{b.classList.toggle("on")}})}});</script>\n</body></html>\n'
row=lambda inner,gap=10: f'<div style="display:flex;flex-wrap:wrap;align-items:center;gap:{gap}px;margin-bottom:14px">{inner}</div>'
lbl=lambda t: f'<div class="t-label" style="margin:0 0 8px">{t}</div>'
C={}
C['Button']=('Controls',260,
 lbl('Variants')+row('<button class="btn btn-blue">Continue</button><button class="btn btn-p">Run task</button><button class="btn btn-t">Connect</button><button class="btn btn-s">Cancel</button><button class="btn btn-g">Skip</button><button class="btn btn-danger">Remove</button><button class="btn btn-df">Delete chat</button>')+
 lbl('Sizes and states')+row('<button class="btn btn-blue lg">Get started</button><button class="btn btn-s sm">Small</button><button class="btn btn-s xs">Extra small</button><button class="btn btn-blue is-loading">Saving</button><button class="btn btn-blue" disabled>Disabled</button>')+
 lbl('Icon buttons')+row(f'<button class="iconbtn" aria-label="Search">{I["search"]}</button><button class="iconbtn on" aria-label="Sidebar">{I["side"]}</button><button class="iconbtn" aria-label="Settings">{I["gear"]}</button>'),
 'Pill buttons in nine variants; one brand-blue primary per view.',
 '''Pill buttons. Every control is a pill (`r-pill`); a badge that does nothing is square-ish (`r-badge`).

| Class | Use |
|---|---|
| `btn btn-blue` | The one primary action in a view. |
| `btn btn-p` | Ink fill: strong action that is not "go" (run, apply). |
| `btn btn-t` | Tonal brand wash: connect, add, secondary go. |
| `btn btn-s` / `btn-g` | Neutral / ghost: cancel, skip. |
| `btn btn-danger` / `btn-df` | Destructive: wash for a step, fill for the final confirm. |

Sizes: default 34px, `lg` 44, `sm` 30, `xs` 26, `icon` square. `is-loading` swaps the label for a spinner and keeps the width. `iconbtn` is a 32px round button; `.on` lights it with `tint`.''')
C['Keycap']=('Controls',110,row('<span class="kc">Ctrl</span><span class="kc">K</span><span style="width:16px"></span><span class="kc">Ctrl</span><span class="kc">Shift</span><span class="kc">N</span>')+'<div class="tk-hints"><span class="tk-hint"><span class="kc">Enter</span> send</span><span class="tk-hint"><span class="kc">Shift</span><span class="kc">Enter</span> new line</span></div>',
 'Keyboard chords in DM Mono on an 18px cap.','Keyboard chords. On Windows write `Ctrl`, `Alt`, `Shift` in full, never the macOS glyphs. `tk-hints` groups chord hints under a composer or a dialog.')
C['Segmented']=('Controls',110,row('<div class="tk-seg"><button class="on">Chat</button><button>Tasks</button><button>Studio</button></div><div class="tk-seg lg"><button>Light</button><button class="on">Dark</button><button>System</button></div>'),
 'Two to five mutually exclusive views.','A 3px well holding 28px buttons; the selected one lifts onto `lift` with `sh-soft`. `lg` is 34px; `full` stretches. Use for views and modes, not for settings that save (use a switch).')
C['Toggles']=('Controls',150,row('<button class="tk-switch on" data-toggle aria-label="On"></button><button class="tk-switch" data-toggle aria-label="Off"></button><button class="tk-switch on" disabled aria-label="Disabled"></button><span style="width:12px"></span>'+f'<button class="tk-check on" data-toggle aria-label="Checked">{I["check"]}</button><button class="tk-check" data-toggle aria-label="Unchecked">{I["check"]}</button><span style="width:12px"></span><span class="tk-radio on"></span><span class="tk-radio"></span>')+
 row('<div class="tk-prog" style="max-width:220px"><i style="width:62%"></i></div><div class="tk-prog tk-prog--amber" style="max-width:120px"><i style="width:88%"></i></div><div class="tk-prog tk-prog--red" style="max-width:120px"><i style="width:97%"></i></div>'),
 'Switch, checkbox, radio and progress.','`tk-switch` (38×22, brand when on) saves immediately. `tk-check` (18px, radius 6) and `tk-radio` live in forms with a submit. `tk-prog` is 6px: brand, amber past a soft limit, critical at the hard limit.')
C['Status']=('Feedback',170,
 lbl('Run state grammar')+row('<span class="hstack"><span class="tx-sdot run"></span> Running</span><span class="hstack"><span class="tx-sdot wait"></span> Waiting for you</span><span class="hstack"><span class="tx-sdot fail"></span> Failed</span><span class="hstack"><span class="tx-sdot filled"></span> Done, unread</span><span class="hstack"><span class="tx-sdot"></span> Read</span>',18)+
 lbl('Dots and spinner')+row('<span class="tk-dot tk-dot--green"></span><span class="tk-dot tk-dot--brand tk-dot--pulse"></span><span class="tk-dot tk-dot--amber"></span><span class="tk-dot tk-dot--red"></span><span class="tk-dot tk-dot--hollow"></span><span class="tk-spin"></span>',14),
 'One dot grammar for every running thing.','Running = brand, pulsing (with a halo so it still reads under reduced motion). Waiting for you = amber. Failed = critical. Finished and unread = filled brand. Read = hollow ring. Never invent a sixth state; never colour by provider.')
C['Chip']=('Feedback',130,row('<span class="tk-chip">Default</span><span class="tk-chip tk-chip--blue">Recommended</span><span class="tk-chip tk-chip--green">Connected</span><span class="tk-chip tk-chip--amber">Key expires soon</span><span class="tk-chip tk-chip--red">Failed</span><span class="tk-chip tk-chip--indigo">Beta</span><span class="tk-chip tk-chip--line">Local</span>')+row('<span class="tk-chip tk-chip--sm">sm</span><span class="tk-chip tk-chip--sm tk-chip--blue">128k context</span>'),
 'Static labels in seven tones.','28px, radius 6 (`r-badge`) because a chip says something and does nothing; a chip that is a button becomes a pill. `--sm` is 22px. Tones: blue, green, amber, red, indigo, line.')
pm=''.join(f'<div class="tk-li" style="min-height:46px">{mark(f)}<div class="body"><div class="t">{n}</div></div></div>' for f,n in PROV[:6])
C['ProviderMark']=('Providers',300,
 lbl('Every provider sits on the same neutral disc')+row(''.join(mark(f) for f,_ in PROV),12)+lbl('Sizes')+row(mark('anthropic','logo logo--xs')+mark('openai','logo logo--sm')+mark('gemini-color')+mark('mistral-color','logo logo--lg')+'<span class="tk-ico tk-ico--mark">C</span>')+
 '<div class="tk-list" style="max-width:420px">'+''.join(f'<div class="tk-li">{mark(f)}<div class="body"><div class="t">{n}</div><div class="d">{d}</div></div><span class="tk-chip tk-chip--sm {c}">{s}</span></div>' for f,n,d,c,s in [('anthropic','Anthropic','API key · 3 models','tk-chip--green','Connected'),('openai','OpenAI','API key · 5 models','tk-chip--green','Connected'),('ollama','Ollama','localhost:11434','tk-chip--line','Local')])+'</div>',
 'Vendor marks in a neutral disc; never a vendor colour.','''The provider-agnostic rule of Atomic design system.

- A provider is shown by its own mark inside `.logo`: a 30px disc on `badge` with an inset `badge-ring`; the mark fills 74%. Sizes `logo--xs` 18, `logo--sm` 22, `logo--lg` 44.
- Never recolour a mark, and never take a vendor colour into the UI: no orange for one provider, green for another. Status, selection and focus always use the Atomic design system tokens.
- No mark yet? Use `tk-ico tk-ico--mark` with the provider's initial.
- Copy is provider-neutral: "model", "provider", "API key"; name a vendor only where the user picked it.''')
C['Input']=('Forms',230,'<div style="display:grid;gap:14px;max-width:420px">'
 '<label class="tk-field"><span class="tk-lbl">API key</span><input class="tk-inp" type="password" value="sk-placeholder-0000"><span class="tk-help">Stored on this device only.</span></label>'
 '<label class="tk-field"><span class="tk-lbl">Base URL</span><input class="tk-inp is-error" value="http//localhost"><span class="tk-help tk-help--err">Enter a full URL, like http://localhost:11434.</span></label>'
 f'<div class="tk-inpwrap">{I["search"]}<input placeholder="Search models"><span class="kc">Ctrl</span><span class="kc">K</span></div></div>',
 'Pill inputs on the well; focus lifts with a brand ring.','`tk-inp` is a 38px pill on `well`; on focus it moves to `lift` with a brand border and `focus-ring`. `is-error` / `is-warn` pair with `tk-help--err` / `--warn`. `sm` 32, `lg` 48. `tk-inpwrap` holds an icon, the field and a chord. Labels are sentence case above the field; helper text below says what happens, not what is required.')
C['Card']=('Surfaces',300,'<div style="display:grid;gap:12px;max-width:520px">'
 '<div class="tk-card pad"><div class="hd">Usage this month</div><div class="cap" style="margin:4px 0 12px">Across every connected provider</div><div class="tk-prog"><i style="width:44%"></i></div></div>'
 f'<div class="tk-notice tk-notice--blue">{I["info"]}<div class="grow">Local models run on this PC. Nothing leaves it.</div></div>'
 f'<div class="tk-notice tk-notice--amber">{I["info"]}<div class="grow">Your key for one provider expires in 3 days.</div><button class="btn btn-s sm">Renew</button></div>'
 f'<div class="tk-notice tk-notice--red">{I["info"]}<div class="grow">The provider refused the request (401).</div></div></div>',
 'Lifted cards and four notice tones.','`tk-card` is `lift`, radius 20, `sh-card`; add `pad` for 18px. `tk-notice` (radius 18) carries one sentence and at most one action: blue informs, amber asks for attention, red reports a failure, green confirms. `tk-well` and `tk-out` (mono) hold read-only output.')
C['List']=('Surfaces',260,'<div class="tk-list" style="max-width:460px">'
 '<div class="tk-li on"><span class="tk-ico tk-ico--blue">'+I['term']+'</span><div class="body"><div class="t">Run tests in the repo</div><div class="d">Running · 2 tools</div></div><span class="m">2m</span></div>'
 '<div class="tk-li"><span class="tk-ico">'+I['pin']+'</span><div class="body"><div class="t">Draft release notes</div><div class="d">Waiting for you</div></div><span class="m">1h</span></div>'
 '<div class="tk-li"><span class="tk-ico">'+I['copy']+'</span><div class="body"><div class="t">Summarise the meeting</div><div class="d">Done</div></div><span class="m">Tue</span></div></div>'
 '<div class="tk-setrow" style="max-width:460px;margin-top:12px"><div class="body"><div class="t">Start with Windows</div><div class="d">Open in the tray when you sign in.</div></div><button class="tk-switch on" data-toggle aria-label="Start with Windows"></button></div>',
 'Card lists with inset dividers, and settings rows.','`tk-list` is a card with 6px padding; `tk-li` rows are at least 46px, radius 14, with title `.t`, description `.d` and meta `.m`. `.on` selects with `brand-wash`. `tk-setrow` (at least 50px) is the settings row: label left, control right.')
C['DataPlate']=('Surfaces',220,'<div style="display:grid;gap:14px;max-width:520px"><dl class="tk-plate"><dt>Model</dt><dd>provider/model-large</dd><dt>Context</dt><dd>128,000 tokens</dd><dt>Endpoint</dt><dd>https://api.example.com/v1</dd></dl>'
 '<table class="tk-tbl"><thead><tr><th>Provider</th><th>Requests</th><th>Tokens</th></tr></thead><tbody><tr><td>Cloud A</td><td class="tnum">1,204</td><td class="tnum">2.1M</td></tr><tr><td>Cloud B</td><td class="tnum">388</td><td class="tnum">640k</td></tr><tr><td>Local</td><td class="tnum">92</td><td class="tnum">88k</td></tr></tbody></table></div>',
 'Key-value plates and dense tables.','`tk-plate` pairs a sans `dt` with a mono `dd` for ids, paths and endpoints. `tk-tbl` has a 32px header and 38px rows; numbers use tabular figures (`tnum`).')
C['Popover']=('Overlays',290,'<div class="tk-pop" style="position:static;width:280px"><div class="tk-pop-h">Choose a model</div>'
 f'<button class="tk-mi on">{mark("anthropic","logo logo--sm")}<div class="body"><div class="t">Large model</div><div class="d">Anthropic</div></div><span class="r">{I["check"]}</span></button>'
 f'<button class="tk-mi">{mark("openai","logo logo--sm")}<div class="body"><div class="t">Fast model</div><div class="d">OpenAI</div></div></button>'
 f'<button class="tk-mi">{mark("ollama","logo logo--sm")}<div class="body"><div class="t">Local model</div><div class="d">Ollama</div></div></button>'
 f'<div class="tk-sep"></div><button class="tk-mi tk-mi--danger">{I["trash"]}<div class="body"><div class="t">Remove provider</div></div></button></div>',
 'Menus and pickers on the pop surface.','`tk-pop` is `lift`, radius 18, `sh-pop`, opening over `t-panel`. `tk-pop-h` titles it; `tk-mi` items are 34px, radius 12, `.on` for the current choice, `tk-mi--danger` for destructive items, `tk-sep` between groups. The model picker always lists providers by their neutral-disc mark.')
C['Modal']=('Overlays',250,'<div style="position:relative;padding:24px;border-radius:18px;background:var(--scrim)"><div class="tk-modal tk-modal--danger" style="position:static;margin:0 auto;max-width:380px"><h4>Delete this chat?</h4><p>Its messages and tool output are removed from this PC. This cannot be undone.</p><div class="acts"><button class="btn btn-s">Cancel</button><button class="btn btn-df">Delete chat</button></div></div></div>',
 'Confirmation dialogs over the scrim.','`tk-modal` sits on `scrim`; `--danger` and `--warn` add a coloured ring. Title is the question in sentence case, body says the consequence, actions right-aligned with the safe one first.')
C['Feedback']=('Feedback',200,'<div style="display:grid;gap:14px;grid-template-columns:1fr 1fr;max-width:620px"><div class="tk-empty" style="padding:18px"><h4>No chats yet</h4><p>Pick a model and say hello.</p><button class="btn btn-blue sm">New chat</button></div>'
 '<div style="display:flex;align-items:flex-start"><span class="tk-tip" style="position:static">Search <span class="kc">Ctrl</span><span class="kc">K</span></span></div></div>',
 'Empty states and tooltips.','`tk-empty` says what is missing and offers the one next step. `tk-tip` is an ink tooltip that names a control and its chord, opening after a short delay.')
# Shell components
def sidebar():
    return (f'<aside class="tx-sidebar"><div class="tx-ws">{MARKIMG}<span>~/projects/tactile</span>{I["chev"]}</div>'
      f'<div style="margin-top:8px"><button class="tx-row plain">{I["plus"]}<span class="t">New chat</span><kbd>Ctrl N</kbd></button><button class="tx-row plain">{I["term"]}<span class="t">Tasks</span></button></div>'
      '<div class="tx-gh">Chats<span class="ct">5</span></div>'
      '<button class="tx-row on"><span class="tx-sdot run"></span><span class="t">Refactor the provider layer</span></button>'
      '<button class="tx-row"><span class="tx-sdot wait"></span><span class="t">Approve file writes</span></button>'
      '<button class="tx-row"><span class="tx-sdot filled"></span><span class="t">Compare three models</span></button>'
      '<button class="tx-row"><span class="tx-sdot fail"></span><span class="t">Nightly build check</span></button>'
      '<button class="tx-row"><span class="tx-sdot"></span><span class="t">Trip packing list</span></button>'
      f'<div class="tx-foot"><button class="tx-row plain">{I["gear"]}<span class="t">Settings</span></button></div></aside>')
def titlebar(title='Refactor the provider layer',sub='3 tools · 12.4k tok'):
    return f'<div class="tx-titlebar"><button class="iconbtn" aria-label="Sidebar">{I["side"]}</button><button class="iconbtn" aria-label="Search">{I["search"]}</button><div class="tx-title"><b>{title}</b><span>{sub}</span></div><div class="tx-tbr"></div>{CAPTION}</div>'
def thread():
    return ('<div class="tx-thread"><div class="tx-col"><div class="tx-user">Move every provider behind one interface and keep the UI neutral.</div>'
      f'<div><button class="tx-turnsum">{I["chev"]}<span>Worked for 48s · 3 tools</span></button></div>'
      f'<div class="tx-tool"><div class="h"><span class="tk-dot tk-dot--green"></span><span class="nm">Read</span><span class="ar">src/providers/index.ts</span><span class="du">0.2s</span></div></div>'
      f'<div class="tx-tool"><div class="h"><span class="tk-spin"></span><span class="nm">Run</span><span class="ar">npm test -- providers</span><span class="du">12s</span></div><pre>✓ adapters/cloud-a  14 passed\n✓ adapters/local    6 passed\n… running adapters/cloud-b</pre></div>'
      '<div class="tx-asst"><div class="tx-reason">Reasoning</div><p>The adapters now share one <code>Provider</code> interface. Each one maps its own errors to the same three states, so the sidebar never needs to know which vendor answered.</p>'
      f'<div class="tx-msgacts"><button class="iconbtn" aria-label="Copy">{I["copy"]}</button><button class="iconbtn" aria-label="Retry">{I["redo"]}</button></div></div></div></div>')
def composer(stop=True):
    btn=f'<button class="tx-send stop" aria-label="Stop"><svg viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor"/></svg></button>' if stop else f'<button class="tx-send" aria-label="Send">{I["up"]}</button>'
    return (f'<div class="tx-composer"><div class="tx-status"><span class="tk-dot tk-dot--brand tk-dot--pulse"></span>Running · step 3 of 5</div><div class="tx-comp"><textarea placeholder="Ask anything, or type / for commands" rows="2"></textarea>'
      f'<div class="tx-cfoot"><button class="iconbtn" aria-label="Attach">{I["clip"]}</button><button class="tx-cchip">{mark("anthropic","logo logo--xs")}Large model{I["chev"]}</button><button class="tx-cchip">Plan mode{I["chev"]}</button>{btn}</div></div></div>')
C['WindowFrame']=('Shell',560,f'<div class="tx-win" style="height:520px">{titlebar()}<div class="tx-body">{sidebar()}<main class="tx-content">{thread()}{composer()}</main></div></div>',
 'The Windows desktop window: 52px band, caption buttons on the right.','''The whole Windows window. The 52px title band is `well` and doubles as the drag region (`-webkit-app-region: drag`; buttons and inputs opt out).

- **Caption buttons** sit on the right: minimise, maximise, close, each 46px wide and the full band high, as Windows draws them (`titleBarOverlay`). Hover is `hover`; close hover is the system red `#C42B1C` with white glyphs, the one non-token colour, owned by Windows.
- Keep app controls clear of them: pad the band's right side by `100vw - env(titlebar-area-width)` + 12px (fallback 138px).
- No traffic-light room on the left: the band starts at 20px, or at 272px past an open sidebar.
- The window is `well` with `sh-pop`; content sits on `paper` in a panel with a 16px top-left radius.''')
C['Sidebar']=('Shell',480,f'<div class="tx-win" style="width:300px;height:440px"><div class="tx-body" style="padding-top:8px">{sidebar()}</div></div>',
 'A floating 260px panel: workspace chip, rows, status dots.','The sidebar is a 260px box painting a lifted panel (`lift`, radius 16, `sh-card`) with an 8px gutter. The workspace chip shows the Atomic design system mark and a mono path. Rows are 34px pills: a status dot, a one-line title, quiet meta or a chord. Group headers are 12px semibold `ink-3`, sentence case, with a count. Collapsed, it becomes a 52px rail of 32px cells.')
C['ChatTurn']=('Shell',420,f'<div class="tx-content" style="margin:0;border-radius:16px;height:400px">{thread()}</div>',
 'User bubble, tool cards, reasoning label and reply.','User turns are right-aligned `panel` bubbles (74% max width). A turn summary collapses the work ("Worked for 48s · 3 tools"). Tool cards are `lift` with an inset `bd` ring: dot, tool name, mono argument, duration; output below in mono. Errors swap to `critical-wash`. The reply is plain text on paper, with a `reasoning` label when thinking is shown, and hover actions underneath.')
C['Composer']=('Shell',230,f'<div style="max-width:720px">{composer(False)}</div>',
 'The composer card: status line, field, model chip, send.','The composer is a `lift` card with radius 26 and `sh-comp`, the only element with that shadow. Above it, a calm status line (dot + words, tabular numbers). The foot holds attach, the model chip (neutral-disc mark + model name, never a vendor colour), mode chips, and the round send button: brand when ready, ink "stop" while running, `panel-2` when empty.')
C['SettingsWindow']=('Shell',470,
 f'<div class="tx-win" style="height:440px">{titlebar("Settings","")}<div class="tx-body"><div class="tx-settings" style="flex:1"><nav class="tx-setnav">'
 f'<button class="tx-row plain">{I["gear"]}<span class="t">General</span></button><button class="tx-row on">{I["key"]}<span class="t">Model providers</span></button><button class="tx-row plain">{I["term"]}<span class="t">Tools</span></button><button class="tx-row plain">{I["info"]}<span class="t">About</span></button></nav>'
 '<section class="tx-setpane"><div class="tk-bar"><h3 class="t-title" style="margin:0">Model providers</h3><span class="grow"></span><button class="btn btn-t sm">Add provider</button></div>'
 '<div class="tk-list">'+''.join(f'<div class="tk-li">{mark(f)}<div class="body"><div class="t">{n}</div><div class="d">{d}</div></div><span class="tk-chip tk-chip--sm {c}">{s}</span></div>' for f,n,d,c,s in [('anthropic','Anthropic','Default for chat','tk-chip--green','Connected'),('gemini-color','Google Gemini','2 models','tk-chip--green','Connected'),('xai','xAI','Key missing','tk-chip--amber','Needs key'),('lmstudio','LM Studio','localhost:1234','tk-chip--line','Local')])+'</div>'
 '<div class="tk-setrow"><div class="body"><div class="t">Fall back to another provider</div><div class="d">If the default refuses or is down, try the next connected one.</div></div><button class="tk-switch on" data-toggle aria-label="Fallback"></button></div></section></div></div></div>',
 'Settings in its own window: nav well and a pane.','Settings opens as its own window with the same Windows band. A 220px nav on `well` (rows like the sidebar) and a pane on `paper` with a `tk-bar` title row. The provider list is the canonical provider-agnostic surface: every vendor on the same disc, status as chips in Atomic design system tones.')
C['Onboarding']=('Shell',440,
 '<div class="tx-win" style="height:420px"><div class="tx-ob" style="flex:1"><div class="tx-ob-rail" style="padding-top:28px"><img src="../../assets/Brand/atomic-mark.svg" width="32" height="32" alt=""><div class="st"><i>1</i>Welcome</div><div class="st on"><i>2</i>Pick a model</div><div class="st"><i>3</i>Try it</div></div>'
 '<div class="tx-ob-main"><div class="t-title">Where should answers come from?</div><div class="cap">Connect any provider, or run a model on this PC. You can add more later.</div><div class="tx-grid">'
 +''.join(f'<button class="tx-opt{" on" if i==0 else ""}">{mark(f)}<div><div class="t">{n}</div><div class="d">{d}</div></div></button>' for i,(f,n,d) in enumerate([('anthropic','Anthropic','API key'),('openai','OpenAI','API key'),('gemini-color','Google Gemini','API key'),('openrouter','OpenRouter','Many models, one key'),('ollama','Ollama','Runs on this PC'),('lmstudio','LM Studio','Runs on this PC')]))+
 '</div><div style="display:flex;gap:8px;margin-top:auto"><span class="grow" style="flex:1"></span><button class="btn btn-g">Back</button><button class="btn btn-blue">Continue</button></div></div></div></div>',
 'First-run wizard: indigo rail and choices.','Onboarding pairs an `indigo` step rail (28px top padding on Windows, no traffic lights) with a paper pane. Provider choices are equal cards in a grid, listed without ranking or vendor colours; the selected card takes a brand ring and `brand-wash`.')
order=list(C)
for n,(g,h,body,summ,readme) in C.items():
    w(f'components/{n}/preview.html',prev(g,h,body))
    w(f'components/{n}/README.md',f'# {n}\n\n{summ} {readme}\n')
# cover
w('components/Cover/preview.html',prev('Overview',400,
 f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:28px;align-items:center;padding:20px 8px">'
 '<div><img src="../../assets/Brand/atomic-wordmark.svg" alt="Atomic design system" style="height:44px;width:auto;margin-bottom:18px"><div class="t-display" style="font-size:30px">Soft, quiet, provider-agnostic.</div>'
 '<p class="t-body" style="color:var(--ink-2);max-width:42ch">A Windows desktop design system for AI apps: pill controls, one brand blue, a five-state status grammar, and every model provider on the same neutral disc.</p>'
 f'<div class="hstack" style="gap:8px;flex-wrap:wrap">{"".join(mark(f,"logo logo--sm") for f,_ in PROV[:8])}</div></div>'
 f'<div class="tx-win" style="height:340px">{titlebar("Provider layer","3 tools")}<div class="tx-body"><main class="tx-content" style="margin:0">{thread()}{composer(False)}</main></div></div></div>'))
dts='// Atomic design system: CSS-class components. Props describe the markup each class expects.\n'+''.join(f'export interface {n}Props {{ /** {C[n][3]} */ className?: string; children?: unknown; }}\n' for n in order)
w('components/index.d.ts',dts)
# brand book
w('README.md','''# Atomic design system

Atomic design system is a Windows desktop design system for AI chat and agent apps. It keeps a soft, tactile look: pill controls on quiet wells, lifted cards, one saturated blue, and a strict status grammar. It is **provider-agnostic**: no model vendor owns its colours, copy or layout.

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
''')
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
groups=[]
seen=[]
for n in ['Cover']+order:
    g='Overview' if n=='Cover' else C[n][0]
    if g not in seen: seen.append(g)
idx={"v":3,"layout":"files","createdOnFiles":{"v":1,"at":now},"title":"Atomic design system","namespace":"Atomic","libraries":[],"sections":{},
 "groups":seen,"assetGroups":{"Brand":{"files":{}},"Providers":{"files":{}}},"blobs":{},"docs":{"sections":[]},
 "lastChange":{"by":"Claude","at":now,"via":"Claude Code · atomic-agent desktop","note":"Atomic design system: Windows desktop system derived from the Soft Tactile stylesheet, provider-agnostic."}}
json.dump(idx,open(P+'/design-system.json','w'),indent=1)
print(order)
