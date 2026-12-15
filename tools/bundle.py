import re,sys,os
src,out=sys.argv[1],sys.argv[2]
css=open(src).read()
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
css=re.sub(r'\n\s*\n+','\n',css)
css=css.replace('--on-critical-muted:#F4C7C4','--on-critical-muted:#FFECEB')
assert 'tomic' not in css
extra=r'''
/* ===== Atomic design system additions: preview base + Windows desktop shell ===== */
body{overflow:auto;padding:16px;background:var(--well)}
:root{--t-state:120ms;--t-panel:180ms;--ease:cubic-bezier(.2,.7,.3,1)}
/* Window */
.tx-win{display:flex;flex-direction:column;background:var(--well);border-radius:8px;box-shadow:var(--sh-pop);overflow:hidden;min-width:0;border:1px solid var(--bd)}
.tx-titlebar{height:52px;flex:none;display:flex;align-items:center;gap:8px;padding:0 0 0 20px;background:var(--well);min-width:0}
.tx-titlebar .tx-title{display:flex;align-items:baseline;gap:10px;min-width:0;flex:0 1 auto;margin-left:4px}
.tx-titlebar .tx-title b{font-size:var(--fs-ui);font-weight:600;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tx-titlebar .tx-title span{font:400 var(--fs-label)/1 var(--font-mono);color:var(--ink-3);white-space:nowrap}
.tx-titlebar .tx-tbr{margin-left:auto;display:flex;align-items:center;gap:6px;padding-right:12px}
.tx-caption{display:flex;align-self:stretch;flex:none}
.tx-caption button{width:46px;height:100%;display:grid;place-items:center;color:var(--ink);background:transparent;border-radius:0;transition:background var(--t-state) var(--ease)}
.tx-caption button svg{width:10px;height:10px}
.tx-caption button:hover{background:var(--hover)}
.tx-caption button.close:hover{background:#c42b1c;color:#fff}
.tx-body{flex:1;display:flex;min-height:0}
/* Sidebar */
.tx-sidebar{width:260px;flex:none;display:flex;flex-direction:column;padding:0 8px 14px 16px;position:relative;isolation:isolate}
.tx-sidebar::before{content:"";position:absolute;z-index:-1;inset:0 0 6px 8px;background:var(--lift);border-radius:var(--r-panel);box-shadow:var(--sh-card)}
.tx-sidebar > *{margin-left:8px}
.tx-ws{display:flex;align-items:center;gap:8px;height:40px;margin-top:10px;padding:0 12px 0 9px;border-radius:var(--r-row);background:var(--well);font:600 var(--fs-cap)/18px var(--font-ui)}
.tx-ws .m{width:22px;height:22px}
.tx-ws span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tx-row{display:flex;align-items:center;gap:9px;width:100%;height:34px;padding:0 8px 0 12px;border-radius:var(--r-pill);color:var(--ink-2);font-size:var(--fs-ui);font-weight:500;transition:background var(--t-state) var(--ease)}
.tx-row:hover{background:var(--hover);color:var(--ink)}
.tx-row.on{background:var(--brand-wash);color:var(--blue)}
.tx-row .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tx-row .m{font:400 var(--fs-micro)/16px var(--font-mono);color:var(--ink-2)}
.tx-row svg{width:16px;height:16px;color:var(--ink-2)}
.tx-row.plain{color:var(--ink)}
.tx-row kbd{margin-left:auto;font:400 var(--fs-label)/1 var(--font-ui);color:var(--ink-3)}
.tx-gh{height:30px;display:flex;align-items:center;margin-top:10px;padding:0 10px;font:600 var(--fs-label)/16px var(--font-ui);color:var(--ink-3)}
.tx-gh .ct{margin-left:6px;font-weight:500;color:var(--ink-2)}
.tx-sdot{width:6px;height:6px;border-radius:50%;flex:none;border:1px solid var(--ink-3)}
.tx-sdot.filled{background:var(--brand);border-color:var(--brand)}
.tx-sdot.run{background:var(--brand);border-color:var(--brand);box-shadow:0 0 0 2px var(--brand-wash-2);animation:pulse 1.6s var(--ease) infinite}
.tx-sdot.wait{background:var(--amber);border-color:var(--amber)}
.tx-sdot.fail{background:var(--critical);border-color:var(--critical)}
.tx-foot{margin-top:auto;padding-top:8px}
/* Content column */
.tx-content{flex:1;min-width:0;display:flex;flex-direction:column;background:var(--paper);border-radius:var(--r-panel) 0 0 0;margin-left:6px}
.tx-thread{flex:1;overflow:auto;padding:28px 28px 8px}
.tx-col{max-width:720px;margin:0 auto;display:flex;flex-direction:column;gap:18px}
/* Chat */
.tx-user{align-self:flex-end;max-width:74%;padding:10px 14px;border-radius:20px 20px 6px 20px;background:var(--panel);font-size:var(--fs-body);line-height:1.5}
.tx-asst{font-size:var(--fs-body);line-height:1.55;color:var(--ink)}
.tx-asst p{margin:0 0 8px}
.tx-asst code{font:400 12.5px/1 var(--font-mono);padding:2px 5px;border-radius:6px;background:var(--hover)}
.tx-turnsum{display:inline-flex;align-items:center;gap:8px;min-height:32px;padding:0 12px 0 10px;border-radius:var(--r-row);color:var(--ink-3);font-size:var(--fs-cap)}
.tx-turnsum:hover{background:var(--hover);color:var(--ink-2)}
.tx-turnsum svg{width:14px;height:14px}
.tx-tool{border-radius:var(--r-row);background:var(--lift);box-shadow:inset 0 0 0 1px var(--bd);overflow:hidden}
.tx-tool .h{display:flex;align-items:center;gap:10px;min-height:40px;padding:0 12px;font-size:var(--fs-cap)}
.tx-tool .h .nm{font-weight:600}
.tx-tool .h .ar{font:400 var(--fs-label)/1 var(--font-mono);color:var(--ink-2);flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tx-tool .h .du{font:400 var(--fs-micro)/1 var(--font-mono);color:var(--ink-3)}
.tx-tool pre{margin:0;padding:10px 14px 12px;border-top:1px solid var(--divider);font:400 var(--fs-label)/1.55 var(--font-mono);color:var(--ink-2);white-space:pre-wrap}
.tx-tool.err{background:var(--critical-wash);box-shadow:none}
.tx-reason{font-size:var(--fs-cap);color:var(--reasoning);font-weight:600}
.tx-msgacts{display:flex;gap:2px;margin-top:6px}
.tx-msgacts .iconbtn{width:24px;height:24px}
.tx-msgacts svg{width:14px;height:14px}
/* Composer */
.tx-composer{max-width:720px;margin:0 auto;width:100%;padding:0 0 18px}
.tx-status{display:flex;align-items:center;gap:8px;min-height:28px;padding:0 8px;font-size:var(--fs-cap);color:var(--ink-2)}
.tx-comp{background:var(--lift);border-radius:var(--r-comp);box-shadow:var(--sh-comp);padding:14px 14px 10px 18px;border:1px solid var(--bd)}
.tx-comp textarea{width:100%;border:0;outline:none;resize:none;background:transparent;font-size:var(--fs-body);line-height:1.5;min-height:46px;color:var(--ink)}
.tx-comp textarea::placeholder{color:var(--ink-3)}
.tx-cfoot{display:flex;align-items:center;gap:6px;margin-top:6px}
.tx-cchip{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 10px 0 6px;border-radius:var(--r-pill);background:var(--hover);font-size:var(--fs-cap);font-weight:500;color:var(--ink)}
.tx-cchip:hover{background:var(--press)}
.tx-cchip svg{width:12px;height:12px;color:var(--ink-2)}
.tx-send{margin-left:auto;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--brand);color:var(--on-strong)}
.tx-send:hover{background:var(--brand-press)}
.tx-send svg{width:16px;height:16px}
.tx-send.stop{background:var(--ink);color:var(--paper)}
.tx-send[disabled]{background:var(--panel-2);color:var(--ink-3);cursor:default}
/* Settings */
.tx-settings{display:flex;min-height:0;background:var(--paper)}
.tx-setnav{width:220px;flex:none;padding:14px 10px;background:var(--well);display:flex;flex-direction:column;gap:1px}
.tx-setpane{flex:1;min-width:0;padding:22px 28px;display:flex;flex-direction:column;gap:14px}
/* Provider mark */
.tx-pm{display:inline-flex;align-items:center;gap:10px}
.tx-pm .n{font-weight:600}
/* Onboarding */
.tx-ob{display:grid;grid-template-columns:240px 1fr;min-height:0;background:var(--paper)}
.tx-ob-rail{background:var(--indigo);color:var(--on-indigo);padding:28px 22px;display:flex;flex-direction:column;gap:10px}
.tx-ob-rail .st{display:flex;align-items:center;gap:10px;font-size:var(--fs-cap);color:var(--indigo-muted)}
.tx-ob-rail .st.on{color:var(--on-indigo);font-weight:600}
.tx-ob-rail .st i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font:600 11px/1 var(--font-ui);font-style:normal;background:var(--glass)}
.tx-ob-main{padding:36px 40px;display:flex;flex-direction:column;gap:16px}
.tx-grid{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}
.tx-opt{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:var(--r-row);background:var(--lift);box-shadow:inset 0 0 0 1px var(--bd);text-align:left}
.tx-opt:hover{box-shadow:inset 0 0 0 1px var(--bd-2)}
.tx-opt.on{box-shadow:inset 0 0 0 1.5px var(--brand);background:var(--brand-wash)}
.tx-opt .d{font-size:var(--fs-label);color:var(--ink-2)}
@media (max-width:640px){.tx-sidebar{display:none}.tx-ob{grid-template-columns:1fr}.tx-ob-rail{display:none}.tx-setnav{display:none}}
'''
open(out,'w').write(css.strip()+'\n'+extra)
open(out,"a").write(".tk-mi > svg,.tk-ico svg,.tk-inpwrap > svg,.tk-notice > svg{width:16px;height:16px}\n")
open(out,'a').write('.tx-titlebar .iconbtn svg,.tx-cfoot .iconbtn svg{width:16px;height:16px}\n.tx-ws > svg{width:14px;height:14px;color:var(--ink-2)}\n.tx-ws span{color:var(--ink)}\n')
open(out,"a").write(":root[data-theme=\"dark\"]{--on-critical-muted:#4A0D09}\n@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){--on-critical-muted:#4A0D09}}\n")
