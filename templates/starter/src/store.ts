import { useEffect, useReducer } from "react";
import type { RunStatus, ThemeChoice } from "atomic-react";
import type { ChatMessage } from "./providers";

export interface Chat {
  id: string;
  title: string;
  status: RunStatus;
  modelKey: string;
  messages: ChatMessage[];
  error?: string;
  updatedAt: number;
}

export interface State {
  chats: Chat[];
  activeId: string | null;
  view: "chat" | "settings";
  theme: ThemeChoice;
  enabled: Record<string, boolean>;
  defaultModel: string;
  sidebarOpen: boolean;
}

export type Action =
  | { type: "newChat" }
  | { type: "select"; id: string }
  | { type: "delete"; id: string }
  | { type: "view"; view: State["view"] }
  | { type: "theme"; theme: ThemeChoice }
  | { type: "toggleProvider"; id: string }
  | { type: "setModel"; key: string }
  | { type: "toggleSidebar" }
  | { type: "send"; id: string; text: string }
  | { type: "chunk"; id: string; text: string }
  | { type: "finish"; id: string; error?: string };

const KEY = "atomic-starter:state";
const uid = () => Math.random().toString(36).slice(2, 10);

const initial: State = {
  chats: [], activeId: null, view: "chat", theme: "system",
  enabled: { demo: true }, defaultModel: "demo/demo", sidebarOpen: true,
};

function load(): State {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return initial;
    const s = { ...initial, ...JSON.parse(raw) } as State;
    // A reply cannot survive a reload: mark anything left running as failed.
    s.chats = s.chats.map((c) => (c.status === "running" ? { ...c, status: "failed", error: "Stopped when the app closed." } : c));
    return s;
  } catch {
    return initial;
  }
}

const patch = (s: State, id: string, f: (c: Chat) => Chat): State => ({ ...s, chats: s.chats.map((c) => (c.id === id ? f(c) : c)) });

function reducer(s: State, a: Action): State {
  switch (a.type) {
    case "newChat": {
      const c: Chat = { id: uid(), title: "New chat", status: "read", modelKey: s.defaultModel, messages: [], updatedAt: Date.now() };
      return { ...s, chats: [c, ...s.chats], activeId: c.id, view: "chat" };
    }
    case "select": {
      const next = patch(s, a.id, (c) => (c.status === "done" ? { ...c, status: "read" } : c));
      return { ...next, activeId: a.id, view: "chat" };
    }
    case "delete": {
      const chats = s.chats.filter((c) => c.id !== a.id);
      return { ...s, chats, activeId: s.activeId === a.id ? chats[0]?.id ?? null : s.activeId };
    }
    case "view": return { ...s, view: a.view };
    case "theme": return { ...s, theme: a.theme };
    case "toggleProvider": return { ...s, enabled: { ...s.enabled, [a.id]: !s.enabled[a.id] } };
    case "setModel": {
      const next = { ...s, defaultModel: a.key };
      return s.activeId ? patch(next, s.activeId, (c) => ({ ...c, modelKey: a.key })) : next;
    }
    case "toggleSidebar": return { ...s, sidebarOpen: !s.sidebarOpen };
    case "send":
      return patch(s, a.id, (c) => ({
        ...c,
        title: c.messages.length === 0 ? a.text.slice(0, 48) : c.title,
        status: "running", error: undefined, updatedAt: Date.now(),
        messages: [...c.messages, { role: "user", content: a.text }, { role: "assistant", content: "" }],
      }));
    case "chunk":
      return patch(s, a.id, (c) => {
        const msgs = c.messages.slice();
        const last = msgs[msgs.length - 1];
        msgs[msgs.length - 1] = { ...last, content: last.content + a.text };
        return { ...c, messages: msgs };
      });
    case "finish":
      return patch(s, a.id, (c) => ({
        ...c,
        status: a.error ? "failed" : s.activeId === a.id ? "read" : "done",
        error: a.error, updatedAt: Date.now(),
      }));
  }
}

export function useStore() {
  const [state, dispatch] = useReducer(reducer, undefined, load);
  useEffect(() => {
    localStorage.setItem(KEY, JSON.stringify(state));
    localStorage.setItem("atomic-starter:theme", state.theme);
  }, [state]);
  return [state, dispatch] as const;
}
