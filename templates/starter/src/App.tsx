import { useCallback, useEffect, useRef, useState } from "react";
import {
  applyTheme, AssistantTurn, Button, Chip, Composer, ComposerChip, Content, Dot, EmptyState, IconButton,
  MenuItem, Modal, Notice, Popover, ProviderMark, Segmented, SettingRow, Sidebar, SidebarGroup, SidebarRow,
  Switch, Thread, TitleBar, ToolCard, UserTurn, Window, WindowBody, Workspace, type ThemeChoice,
} from "atomic-react";
import { useStore, type Chat } from "./store";
import { allModels, findModel, modelKey, providerById, providers } from "./providers";
import { desktop, isDesktop, useMaximised } from "./desktop";
import { AlertIcon, BackIcon, GearIcon, PanelIcon, PlusIcon, TrashIcon } from "./icons";

export function App() {
  const [s, dispatch] = useStore();
  const maximised = useMaximised();
  const [draft, setDraft] = useState("");
  const [pickerOpen, setPickerOpen] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const aborts = useRef(new Map<string, AbortController>());
  const active = s.chats.find((c) => c.id === s.activeId) ?? null;
  const model = findModel(active?.modelKey ?? s.defaultModel);
  const provider = providerById(model.providerId)!;

  useEffect(() => applyTheme(s.theme), [s.theme]);

  // Keyboard: Ctrl+N new chat, Ctrl+, settings, Ctrl+B sidebar.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (!(e.ctrlKey || e.metaKey)) return;
      if (e.key === "n") { e.preventDefault(); dispatch({ type: "newChat" }); }
      else if (e.key === ",") { e.preventDefault(); dispatch({ type: "view", view: "settings" }); }
      else if (e.key === "b") { e.preventDefault(); dispatch({ type: "toggleSidebar" }); }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [dispatch]);

  const send = useCallback(async () => {
    const text = draft.trim();
    if (!text) return;
    const chat: Chat | null = active;
    if (!chat) return;
    if (chat.status === "running") return;
    setDraft("");
    const id = chat.id;
    dispatch({ type: "send", id, text });
    const p = providerById(findModel(chat.modelKey).providerId);
    if (!p?.stream || !s.enabled[p.id]) {
      dispatch({ type: "finish", id, error: `${p?.name ?? "This provider"} is not connected. Open Settings → Providers, or switch to the Demo model.` });
      return;
    }
    const ac = new AbortController();
    aborts.current.set(id, ac);
    try {
      for await (const chunk of p.stream([...chat.messages, { role: "user", content: text }], findModel(chat.modelKey), ac.signal)) {
        dispatch({ type: "chunk", id, text: chunk });
      }
      dispatch({ type: "finish", id });
    } catch (e) {
      dispatch({ type: "finish", id, error: (e as Error).name === "AbortError" ? "Stopped." : (e as Error).message });
    } finally {
      aborts.current.delete(id);
    }
  }, [active, draft, dispatch, s.enabled]);

  // A message typed before any chat existed is sent once the new chat is active.
  const pendingSend = useRef(false);
  useEffect(() => { if (pendingSend.current && active) { pendingSend.current = false; void send(); } }, [active, send]);

  const running = s.chats.filter((c) => c.status === "running").length;

  return (
    <Window className="app-win">
      <TitleBar
        title={s.view === "settings" ? "Settings" : active?.title ?? "Atomic Starter"}
        subtitle={s.view === "chat" && active ? `${active.messages.filter((m) => m.role === "user").length} messages · ${model.label}` : undefined}
        leading={<>
          <IconButton aria-label="Toggle sidebar (Ctrl+B)" active={s.sidebarOpen} onClick={() => dispatch({ type: "toggleSidebar" })}><PanelIcon /></IconButton>
          {s.view === "settings" && <IconButton aria-label="Back to chat" onClick={() => dispatch({ type: "view", view: "chat" })}><BackIcon /></IconButton>}
        </>}
        trailing={s.view === "chat" && active ? <IconButton aria-label="Delete chat" onClick={() => setConfirmDelete(true)}><TrashIcon /></IconButton> : undefined}
        hideCaption={!isDesktop}
        maximised={maximised}
        onMinimise={desktop.minimise}
        onMaximise={desktop.toggleMaximise}
        onClose={desktop.close}
      />
      <WindowBody>
        {s.sidebarOpen && (
          <Sidebar footer={<SidebarRow icon={<GearIcon />} active={s.view === "settings"} onClick={() => dispatch({ type: "view", view: "settings" })}>Settings</SidebarRow>}>
            <Workspace mark="/atomic-mark.svg">Atomic Starter</Workspace>
            <div style={{ marginTop: 8 }}>
              <SidebarRow icon={<PlusIcon />} shortcut="Ctrl N" onClick={() => dispatch({ type: "newChat" })}>New chat</SidebarRow>
            </div>
            <SidebarGroup label="Chats" count={s.chats.length} />
            {s.chats.map((c) => (
              <SidebarRow key={c.id} status={c.status} active={s.view === "chat" && c.id === s.activeId} onClick={() => dispatch({ type: "select", id: c.id })}>{c.title}</SidebarRow>
            ))}
          </Sidebar>
        )}
        <Content style={{ display: "flex", flexDirection: "column" }}>
          {s.view === "settings" ? (
            <SettingsView theme={s.theme} enabled={s.enabled}
              onTheme={(t) => dispatch({ type: "theme", theme: t })}
              onToggle={(id) => dispatch({ type: "toggleProvider", id })} />
          ) : (
            <>
              <div className="app-scroll">
                {!active || active.messages.length === 0 ? (
                  <div style={{ display: "grid", placeItems: "center", height: "100%" }}>
                    <EmptyState title={active ? "Say hello" : "No chats yet"}
                      action={!active ? <Button variant="primary" size="sm" onClick={() => dispatch({ type: "newChat" })}>New chat</Button> : undefined}>
                      Pick a model below and ask anything. The Demo model answers locally.
                    </EmptyState>
                  </div>
                ) : (
                  <Thread>
                    {active.messages.map((m, i) => m.role === "user"
                      ? <UserTurn key={i}>{m.content}</UserTurn>
                      : <div key={i}>
                          {i === active.messages.length - 1 && active.status === "running" && (
                            <ToolCard name="Stream" arg={`${provider.name} · ${model.label}`} state="running" />
                          )}
                          {m.content && <AssistantTurn><p className="app-reply">{m.content}</p></AssistantTurn>}
                        </div>)}
                    {active.error && <Notice tone="red" icon={<AlertIcon />}>{active.error}</Notice>}
                  </Thread>
                )}
              </div>
              <div className="app-composer-wrap">
                {pickerOpen && (
                  <Popover heading="Choose a model" className="app-picker" onKeyDown={(e) => e.key === "Escape" && setPickerOpen(false)}>
                    {allModels.map((mdl) => {
                      const p = providerById(mdl.providerId)!;
                      return (
                        <MenuItem key={modelKey(mdl)} label={mdl.label} detail={s.enabled[p.id] ? p.name : `${p.name} · not connected`}
                          leading={<ProviderMark size="sm" src={p.logo} name={p.name} />}
                          selected={modelKey(mdl) === modelKey(model)}
                          onClick={() => { dispatch({ type: "setModel", key: modelKey(mdl) }); setPickerOpen(false); }} />
                      );
                    })}
                  </Popover>
                )}
                <Composer
                  value={draft}
                  onChange={(e) => setDraft(e.target.value)}
                  placeholder="Ask anything"
                  aria-label="Message"
                  onSend={() => { if (!active) { pendingSend.current = true; dispatch({ type: "newChat" }); } else void send(); }}
                  sendDisabled={!draft.trim() || active?.status === "running"}
                  status={running ? <><Dot tone="brand" pulse /> {running === 1 ? "Running" : `${running} chats running`}</> : undefined}
                  tools={<>
                    <ComposerChip aria-haspopup="menu" aria-expanded={pickerOpen} onClick={() => setPickerOpen((o) => !o)}
                      leading={<ProviderMark size="xs" src={provider.logo} name={provider.name} />}>{model.label}</ComposerChip>
                    {active?.status === "running" && <Button size="xs" variant="ghost" onClick={() => aborts.current.get(active.id)?.abort()}>Stop</Button>}
                  </>}
                />
              </div>
            </>
          )}
        </Content>
      </WindowBody>
      <Modal open={confirmDelete} onClose={() => setConfirmDelete(false)} tone="danger" title="Delete this chat?"
        actions={<>
          <Button onClick={() => setConfirmDelete(false)}>Cancel</Button>
          <Button variant="danger-fill" onClick={() => { if (active) { aborts.current.get(active.id)?.abort(); dispatch({ type: "delete", id: active.id }); } setConfirmDelete(false); }}>Delete chat</Button>
        </>}>
        Its messages are removed from this device. This cannot be undone.
      </Modal>
    </Window>
  );
}

function SettingsView({ theme, enabled, onTheme, onToggle }: {
  theme: ThemeChoice; enabled: Record<string, boolean>;
  onTheme: (t: ThemeChoice) => void; onToggle: (id: string) => void;
}) {
  return (
    <div className="app-settings">
      <h2>Settings</h2>
      <h3>Appearance</h3>
      <SettingRow title="Theme" detail="System follows your device's light or dark setting.">
        <Segmented aria-label="Theme" value={theme} onChange={onTheme}
          options={[{ value: "system", label: "System" }, { value: "light", label: "Light" }, { value: "dark", label: "Dark" }]} />
      </SettingRow>
      <h3>Providers</h3>
      {providers.map((p) => (
        <SettingRow key={p.id}
          title={<span className="hstack" style={{ gap: 10 }}><ProviderMark size="sm" src={p.logo} name={p.name} />{p.name}
            {p.stream ? <Chip tone="green" small>Works now</Chip> : <Chip tone="line" small>Needs wiring</Chip>}</span>}
          detail={p.kind}>
          <Switch checked={!!enabled[p.id]} onChange={() => onToggle(p.id)} aria-label={`Enable ${p.name}`} />
        </SettingRow>
      ))}
      <h3>Desktop</h3>
      <SettingRow title="Running as" detail={isDesktop ? "Native Windows app (Tauri)." : "Web app. Run `npm run desktop` for the native window."}>
        <Chip tone={isDesktop ? "blue" : "line"}>{isDesktop ? "Desktop" : "Browser"}</Chip>
      </SettingRow>
    </div>
  );
}
