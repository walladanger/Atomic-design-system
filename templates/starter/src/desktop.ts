/**
 * Bridges the title bar's caption buttons to the native window when running
 * inside Tauri. In a browser, `isDesktop` is false and the caption is hidden.
 */
import { useEffect, useState } from "react";

export const isDesktop = typeof window !== "undefined" && "__TAURI_INTERNALS__" in window;

async function win() {
  const { getCurrentWindow } = await import("@tauri-apps/api/window");
  return getCurrentWindow();
}

export const desktop = {
  minimise: async () => (await win()).minimize(),
  toggleMaximise: async () => (await win()).toggleMaximize(),
  close: async () => (await win()).close(),
};

export function useMaximised() {
  const [max, setMax] = useState(false);
  useEffect(() => {
    if (!isDesktop) return;
    let off: (() => void) | undefined;
    (async () => {
      const w = await win();
      setMax(await w.isMaximized());
      off = await w.onResized(async () => setMax(await w.isMaximized()));
    })();
    return () => off?.();
  }, []);
  return max;
}
