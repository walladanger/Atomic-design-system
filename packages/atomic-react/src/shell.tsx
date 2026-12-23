import type { ButtonHTMLAttributes, CSSProperties, HTMLAttributes, ReactNode, TextareaHTMLAttributes } from "react";
import { cx } from "./cx";
import { ChevronDownIcon, CloseIcon, MaximiseIcon, MinimiseIcon, RestoreIcon, SendIcon } from "./icons";
import { StatusDot, type RunStatus } from "./primitives";

/** The Windows desktop window: title bar on top, body below. */
export function Window({ className, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return <div className={cx("tx-win", className)} {...rest} />;
}

export interface TitleBarProps {
  title?: ReactNode;
  subtitle?: ReactNode;
  /** Icon buttons on the left (sidebar toggle, search). */
  leading?: ReactNode;
  /** Extra controls just left of the caption buttons. */
  trailing?: ReactNode;
  maximised?: boolean;
  onMinimise?: () => void;
  onMaximise?: () => void;
  onClose?: () => void;
  /** Hide the caption buttons, e.g. in a browser. */
  hideCaption?: boolean;
  className?: string;
}
/** 52px band. Caption buttons sit on the right, 46px wide; close turns red on hover. */
export function TitleBar({ title, subtitle, leading, trailing, maximised, onMinimise, onMaximise, onClose, hideCaption, className }: TitleBarProps) {
  return (
    <div className={cx("tx-titlebar", className)} data-tauri-drag-region="" style={{ WebkitAppRegion: "drag" } as CSSProperties}>
      <NoDrag>{leading}</NoDrag>
      {title && <div className="tx-title"><b>{title}</b>{subtitle && <span>{subtitle}</span>}</div>}
      <div className="tx-tbr"><NoDrag>{trailing}</NoDrag></div>
      {!hideCaption && (
        <div className="tx-caption" style={{ WebkitAppRegion: "no-drag" } as CSSProperties}>
          <button type="button" aria-label="Minimise" onClick={onMinimise}><MinimiseIcon /></button>
          <button type="button" aria-label={maximised ? "Restore" : "Maximise"} onClick={onMaximise}>{maximised ? <RestoreIcon /> : <MaximiseIcon />}</button>
          <button type="button" className="close" aria-label="Close" onClick={onClose}><CloseIcon /></button>
        </div>
      )}
    </div>
  );
}
const NoDrag = ({ children }: { children?: ReactNode }) =>
  children ? <span style={{ display: "contents", WebkitAppRegion: "no-drag" } as CSSProperties}>{children}</span> : null;

export function WindowBody({ className, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return <div className={cx("tx-body", className)} {...rest} />;
}
export function Content({ className, ...rest }: HTMLAttributes<HTMLElement>) {
  return <main className={cx("tx-content", className)} {...rest} />;
}

/* Sidebar */
export function Sidebar({ className, footer, children, ...rest }: HTMLAttributes<HTMLElement> & { footer?: ReactNode }) {
  return (
    <aside className={cx("tx-sidebar", className)} {...rest}>
      {children}
      {footer && <div className="tx-foot">{footer}</div>}
    </aside>
  );
}
export function Workspace({ mark, children, className, ...rest }: HTMLAttributes<HTMLDivElement> & { mark?: string }) {
  return (
    <div className={cx("tx-ws", className)} {...rest}>
      {mark && <img className="m" src={mark} alt="" />}
      <span>{children}</span>
      <ChevronDownIcon />
    </div>
  );
}
export function SidebarGroup({ label, count }: { label: ReactNode; count?: number }) {
  return <div className="tx-gh">{label}{count !== undefined && <span className="ct">{count}</span>}</div>;
}
export interface SidebarRowProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  /** A chat or task row shows its status dot; a plain row shows `icon`. */
  status?: RunStatus;
  icon?: ReactNode;
  shortcut?: string;
  active?: boolean;
}
export function SidebarRow({ status, icon, shortcut, active, className, children, type = "button", ...rest }: SidebarRowProps) {
  return (
    <button type={type} aria-current={active ? "page" : undefined} className={cx("tx-row", active && "on", !status && "plain", className)} {...rest}>
      {status ? <StatusDot status={status} /> : icon}
      <span className="t">{children}</span>
      {shortcut && <kbd>{shortcut}</kbd>}
    </button>
  );
}

/* Chat */
export function Thread({ className, children, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return <div className={cx("tx-thread", className)} {...rest}><div className="tx-col">{children}</div></div>;
}
export const UserTurn = ({ children }: { children: ReactNode }) => <div className="tx-user">{children}</div>;
export function AssistantTurn({ reasoning, children }: { reasoning?: ReactNode; children: ReactNode }) {
  return <div className="tx-asst">{reasoning && <div className="tx-reason">{reasoning}</div>}{children}</div>;
}
export interface ToolCardProps {
  name: ReactNode; arg?: ReactNode; duration?: ReactNode;
  state: "running" | "done" | "failed";
  output?: ReactNode;
}
export function ToolCard({ name, arg, duration, state, output }: ToolCardProps) {
  return (
    <div className="tx-tool">
      <div className="h">
        {state === "running" ? <span className="tk-spin" aria-label="Running" /> : <span className={cx("tk-dot", state === "done" ? "tk-dot--green" : "tk-dot--red")} aria-label={state} />}
        <span className="nm">{name}</span>
        {arg && <span className="ar">{arg}</span>}
        {duration && <span className="du">{duration}</span>}
      </div>
      {output && <pre>{output}</pre>}
    </div>
  );
}

export interface ComposerProps extends TextareaHTMLAttributes<HTMLTextAreaElement> {
  status?: ReactNode;
  /** Chips and buttons in the footer, before the send button. */
  tools?: ReactNode;
  onSend?: () => void;
  sendDisabled?: boolean;
}
export function Composer({ status, tools, onSend, sendDisabled, rows = 2, onKeyDown, ...textarea }: ComposerProps) {
  return (
    <div className="tx-composer">
      {status && <div className="tx-status">{status}</div>}
      <div className="tx-comp">
        <textarea rows={rows} onKeyDown={(e) => { onKeyDown?.(e); if (e.key === "Enter" && !e.shiftKey && !e.defaultPrevented) { e.preventDefault(); if (!sendDisabled) onSend?.(); } }} {...textarea} />
        <div className="tx-cfoot">
          {tools}
          <button type="button" className="tx-send" aria-label="Send" disabled={sendDisabled} onClick={onSend}><SendIcon /></button>
        </div>
      </div>
    </div>
  );
}
export function ComposerChip({ leading, children, className, type = "button", ...rest }: ButtonHTMLAttributes<HTMLButtonElement> & { leading?: ReactNode }) {
  return <button type={type} className={cx("tx-cchip", className)} {...rest}>{leading}{children}<ChevronDownIcon /></button>;
}
