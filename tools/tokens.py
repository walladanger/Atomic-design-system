import json,sys
def hx(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mix(h,p): r,g,b=hx(h); return f"rgba({r},{g},{b},{p})"
light={"paper":"#ffffff","panel":"#f4f5f6","panel-2":"#ebedef","ground":"#e3e5e7","well":"#f1f2f4","lift":"#ffffff","tint":"#e3ecff",
 "ink":"#101112","ink-2":"#4a4e52","ink-3":"#575b60","line":"#d8dbde","line-hair":"#ebedef",
 "accent":"#0b3d91","accent-deep":"#082c6b","amber":"#e8a317","amber-text":"#7a5300","critical":"#c4342f","success":"#136c33","reasoning":"#6b30bd",
 "black":"#0b0b0c","on-fill":"#ffffff","badge":"#ffffff","on-critical-muted":"#ffeceb","hl":"rgba(255,255,255,0.8)"}
dark={"paper":"#0e0f10","panel":"#17191b","panel-2":"#1e2124","ground":"#000000","well":"#0b0c0d","lift":"#1a1c1f","tint":"#16233f",
 "ink":"#edeff1","ink-2":"#a6acb2","ink-3":"#9aa0a6","line":"#2a2e32","line-hair":"#212528",
 "accent":"#5b9dff","accent-deep":"#8fbcff","amber":"#f0b44a","amber-text":"#f0b44a","critical":"#ff6a5c","success":"#5edb81","reasoning":"#bb9af4",
 "black":"#000000","on-fill":"#0b0b0c","badge":"#d3d7db","on-critical-muted":"#4a0d09","hl":"rgba(255,255,255,0.06)"}
same={"brand":"#006aff","brand-press":"#0058d6","on-strong":"#ffffff","indigo":"#294793","on-indigo":"#eef1f6","indigo-muted":"#b9c8ea",
 "critical-block":"#ad2e29","caution-on-indigo":"#ffd27a","badge-ring":"rgba(16,17,18,0.1)",
 "glass":"rgba(255,255,255,0.16)","scrim":"rgba(10,12,20,0.32)","shade-40":"rgba(0,0,0,0.4)"}
usage={"paper":"Page and message canvas.","panel":"Quiet panels and side wells.","panel-2":"Hover on a panel; disabled fill.","ground":"Window ground behind floating panels.",
 "well":"Input wells, window chrome, the title bar band.","lift":"Raised surfaces: cards, sidebar panel, popovers.","tint":"Selected icon button background.",
 "ink":"Primary text and icons.","ink-2":"Secondary text, meta.","ink-3":"Tertiary text, placeholders, idle icons (4.5:1 on paper).","line":"Visible borders.","line-hair":"Hairlines inside lists.",
 "accent":"Text links and selected text (named --blue in the kit).","accent-deep":"Link hover.","amber":"Waiting-for-you dots and fills.","amber-text":"Amber text on light surfaces.",
 "critical":"Failed state, destructive actions.","success":"Done and connected text.","reasoning":"Reasoning / thinking label.","black":"Darkest fill.","on-fill":"Text on an ink fill.",
 "badge":"Neutral disc behind provider marks. Never a vendor colour.","hl":"Top-edge highlight inside raised cards.",
 "brand":"Primary action, focus ring, running state. The only saturated hue in the UI.","brand-press":"Primary action pressed.","on-strong":"Text on brand fill.",
 "indigo":"Onboarding and promo blocks.","on-indigo":"Text on indigo.","indigo-muted":"Secondary text on indigo.","critical-block":"Destructive block fill.",
 "on-critical-muted":"Secondary text on a critical block.","caution-on-indigo":"Warning text on indigo.","badge-ring":"Inset ring around the provider disc.","glass":"Glass button on indigo.",
 "scrim":"Modal backdrop.","shade-40":"Image overlays."}
toks=[]
for k in light: toks.append({"name":k,"value":{"light":light[k],"dark":dark[k]},"usage":usage.get(k,"")})
for k,v in same.items(): toks.append({"name":k,"value":v,"usage":usage.get(k,"")})
washes=[("bd","ink",.09,"Default 1px borders (ink 9%)."),("bd-2","ink",.14,"Stronger borders: keycaps, checkboxes (ink 14%)."),("hover","ink",.06,"Hover wash and neutral button fill (ink 6%)."),
 ("press","ink",.10,"Pressed wash (ink 10%)."),("divider","ink",.06,"Inset list dividers."),("brand-wash","brand",.11,"Selected row, tonal button (brand 11%)."),
 ("brand-wash-2","brand",.18,"Selected row hover, text selection (brand 18%)."),("amber-wash","amber",.18,"Amber chip and notice fill."),("critical-wash","critical",.11,"Danger button and notice fill."),("success-tint","success",.12,"Success chip fill.")]
allc={**{k:(light[k],dark[k]) for k in light}, "brand":("#006aff","#006aff")}
for n,src,p,u in washes:
    a,b=allc[src]; toks.append({"name":n,"value":{"light":mix(a,p),"dark":mix(b,p)},"usage":u})
fs=[("fs-micro",11,"Row meta, timestamps."),("fs-label",12,"Labels, chips, helper text."),("fs-cap",13,"Captions, sidebar group text."),("fs-ui",14,"Default control and body text."),
 ("fs-body",14.5,"Chat message body."),("fs-lead",15,"Lead lines, card titles."),("fs-sub",17,"Section titles."),("fs-title",20,"Pane titles."),("fs-display",34,"Onboarding and empty-state display.")]
T={"color":{"themes":[{"id":"light","name":"Paper (light)"},{"id":"dark","name":"Ink (dark)"}],"tokens":toks},
 "type":{"fonts":[{"family":"Figtree","file":"Figtree-var-latin.woff2","weight":"300 900"},{"family":"Figtree","file":"Figtree-var-latin-ext.woff2","weight":"300 900","unicodeRange":"U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF"},
  {"family":"DM Mono","file":"DMMono-400-latin.woff2","weight":"400"},{"family":"DM Mono","file":"DMMono-500-latin.woff2","weight":"500"},
  {"family":"Inter","file":"Inter-400-latin.woff2","weight":"400"},{"family":"Inter","file":"Inter-500-latin.woff2","weight":"500"},{"family":"Inter","file":"Inter-600-latin.woff2","weight":"600"},
  {"family":"Inter","file":"Inter-400-cyrillic.woff2","weight":"400","unicodeRange":"U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116"}],
  "families":{"ui":"\"Figtree\", \"Inter\", system-ui, sans-serif","mono":"\"DM Mono\", ui-monospace, SFMono-Regular, Menlo, monospace"},
  "groups":[{"name":"Interface","family":"ui","styles":[
    {"name":"t-display","fontSize":34,"lineHeight":1.1,"fontWeight":600,"letterSpacing":"-0.04em","sample":"Good evening","usage":"Onboarding and empty chat greeting."},
    {"name":"t-title","fontSize":20,"lineHeight":1.2,"fontWeight":600,"letterSpacing":"-0.03em","sample":"Model providers","usage":"Pane titles."},
    {"name":"t-sub","fontSize":17,"lineHeight":1.25,"fontWeight":600,"letterSpacing":"-0.02em","sample":"Connected accounts","usage":"Section titles."},
    {"name":"t-lead","fontSize":15,"lineHeight":1.33,"fontWeight":600,"letterSpacing":"-0.015em","sample":"Card title","usage":"Card and modal titles."},
    {"name":"t-body","fontSize":14.5,"lineHeight":1.5,"fontWeight":400,"sample":"Here is what I found in the repository.","usage":"Message body."},
    {"name":"t-ui","fontSize":14,"lineHeight":1.45,"fontWeight":500,"letterSpacing":"-0.003em","sample":"New chat","usage":"Controls, rows, buttons."},
    {"name":"t-cap","fontSize":13,"lineHeight":1.45,"fontWeight":400,"sample":"Last used 2 minutes ago","usage":"Captions."},
    {"name":"t-label","fontSize":12,"lineHeight":1.45,"fontWeight":600,"sample":"Chats","usage":"Group headers, labels, sentence case."}]},
   {"name":"Code","family":"mono","styles":[{"name":"t-mono","fontSize":12,"lineHeight":1.5,"fontWeight":400,"sample":"~/projects/tactile","usage":"Paths, ids, token counts, tool output."},
    {"name":"t-mono-micro","fontSize":11,"lineHeight":1.45,"fontWeight":500,"sample":"12.4k tok","usage":"Row meta, keycaps."}]}]},
 "spacing":{"tokens":[{"name":n,"value":v,"usage":u} for n,v,u in [("s1",4,"Icon-to-label inside chips."),("s2",8,"Default gap."),("s3",8,"Stack gap (alias step)."),("s4",12,"Row padding."),("s5",16,"Card padding, stacks."),("s6",24,"Section gap."),("s7",24,"Pane gutter."),("s8",32,"Large section gap."),("s9",48,"Empty-state air."),("s10",64,"Onboarding air.")]]},
 "radius":{"tokens":[{"name":n,"value":v,"usage":u} for n,v,u in [("r-kbd",6,"Keycaps."),("r-badge",6,"Static chips: a badge is square-ish, a control is a pill."),("r-well",12,"Wells and menu items."),("r-row",14,"List rows, tool cards."),("r-panel",16,"Sidebar panel."),("r-pop",18,"Popovers, the window, notices."),("r-card",20,"Cards."),("r-block",22,"Feature blocks."),("r-sheet",24,"Sheets and modals."),("r-comp",26,"The composer card."),("r-pill",999,"Every control: buttons, inputs, rows.")]]},
 "shadow":{"tokens":[
  {"name":"sh-card","value":{"light":"0 1px 2px rgba(16,17,18,0.05), 0 10px 28px -12px rgba(16,17,18,0.18)","dark":"0 0 0 1px rgba(255,255,255,0.05), 0 10px 28px -12px rgba(0,0,0,0.7)"},"usage":"Cards and the floating sidebar."},
  {"name":"sh-pop","value":{"light":"0 0 0 1px rgba(16,17,18,0.07), 0 28px 64px -18px rgba(16,17,18,0.38)","dark":"0 0 0 1px rgba(255,255,255,0.08), 0 28px 64px -18px rgba(0,0,0,0.85)"},"usage":"Popovers, menus, the window."},
  {"name":"sh-comp","value":{"light":"0 14px 40px -12px rgba(41,71,147,0.3), inset 0 1px 0 rgba(255,255,255,0.8)","dark":"0 0 0 1px rgba(255,255,255,0.07), 0 14px 40px -12px rgba(0,0,0,0.8), inset 0 1px 0 rgba(255,255,255,0.06)"},"usage":"The composer card only."},
  {"name":"sh-soft","value":{"light":"0 1px 3px rgba(0,0,0,0.14)","dark":"0 0 0 1px rgba(255,255,255,0.06), 0 1px 3px rgba(0,0,0,0.5)"},"usage":"Segment thumb, switch knob."},
  {"name":"focus-ring","value":"0 0 0 4px rgba(0,106,255,0.18)","usage":"Focused inputs (with a brand border)."}]},
 "duration":{"note":"Reduced motion sets both to 0ms; spinners keep turning slowly.","tokens":[{"name":"t-state","value":"120ms","usage":"Hover and state changes."},{"name":"t-panel","value":"180ms","usage":"Panels and popovers opening."}]},
 "easing":{"tokens":[{"name":"ease","value":"cubic-bezier(0.2, 0.7, 0.3, 1)","usage":"Every transition."}]},
 "fontSize":{"note":"The kit's size scale, as custom properties.","tokens":[{"name":n,"value":v,"usage":u} for n,v,u in fs]}}
json.dump(T,open(sys.argv[1],'w'),indent=1)
