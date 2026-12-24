/**
 * Provider-agnostic model layer. Every provider implements the same interface,
 * so the UI never needs to know which vendor answered.
 *
 * The starter ships one working provider, "demo", which streams a canned reply
 * locally. The others are listed so the picker and settings look real; wire
 * them up by implementing `stream` (see PROMPT.md at the repository root, Part 1).
 */
import anthropic from "atomic-css/providers/anthropic.svg";
import openai from "atomic-css/providers/openai.svg";
import gemini from "atomic-css/providers/gemini-color.svg";
import ollama from "atomic-css/providers/ollama.svg";
import openrouter from "atomic-css/providers/openrouter.svg";
import lmstudio from "atomic-css/providers/lmstudio.svg";

export interface ChatMessage { role: "user" | "assistant"; content: string }

export interface Model { id: string; label: string; providerId: string }

export interface Provider {
  id: string;
  name: string;
  logo: string;
  /** How it connects, shown under the name in settings. */
  kind: "API key" | "Runs on this PC" | "Built in";
  models: Model[];
  /** Streams the reply as text chunks. Throw to report a failure. */
  stream?: (messages: ChatMessage[], model: Model, signal: AbortSignal) => AsyncIterable<string>;
}

const sleep = (ms: number, signal: AbortSignal) =>
  new Promise<void>((res, rej) => {
    const t = setTimeout(res, ms);
    signal.addEventListener("abort", () => { clearTimeout(t); rej(new DOMException("Aborted", "AbortError")); }, { once: true });
  });

async function* demoStream(messages: ChatMessage[], _model: Model, signal: AbortSignal) {
  const last = messages[messages.length - 1]?.content ?? "";
  const reply =
    `This is the built-in demo provider, so nothing left your machine. You said: “${last.slice(0, 140)}”.\n\n` +
    "Connect a real provider in Settings → Providers. Each one implements the same `stream()` function, " +
    "so the sidebar, status dots and composer work unchanged.";
  for (const word of reply.split(/(\s+)/)) {
    await sleep(18, signal);
    yield word;
  }
}

const m = (providerId: string, id: string, label: string): Model => ({ id, label, providerId });

export const providers: Provider[] = [
  { id: "demo", name: "Demo", logo: "/atomic-mark.svg", kind: "Built in", models: [m("demo", "demo", "Demo model")], stream: demoStream },
  { id: "anthropic", name: "Anthropic", logo: anthropic, kind: "API key", models: [m("anthropic", "large", "Large model"), m("anthropic", "fast", "Fast model")] },
  { id: "openai", name: "OpenAI", logo: openai, kind: "API key", models: [m("openai", "large", "Large model")] },
  { id: "gemini", name: "Google Gemini", logo: gemini, kind: "API key", models: [m("gemini", "large", "Large model")] },
  { id: "openrouter", name: "OpenRouter", logo: openrouter, kind: "API key", models: [m("openrouter", "any", "Any model")] },
  { id: "ollama", name: "Ollama", logo: ollama, kind: "Runs on this PC", models: [m("ollama", "local", "Local model")] },
  { id: "lmstudio", name: "LM Studio", logo: lmstudio, kind: "Runs on this PC", models: [m("lmstudio", "local", "Local model")] },
];

export const providerById = (id: string) => providers.find((p) => p.id === id);
export const allModels = providers.flatMap((p) => p.models);
export const modelKey = (mdl: Model) => `${mdl.providerId}/${mdl.id}`;
export const findModel = (key: string) => allModels.find((x) => modelKey(x) === key) ?? allModels[0];
