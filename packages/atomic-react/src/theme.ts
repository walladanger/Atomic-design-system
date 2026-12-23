export type ThemeChoice = "light" | "dark" | "system";
/** Sets data-theme on <html>. "system" removes it so the OS decides. */
export function applyTheme(theme: ThemeChoice, root: HTMLElement = document.documentElement) {
  if (theme === "system") root.removeAttribute("data-theme");
  else root.setAttribute("data-theme", theme);
}
