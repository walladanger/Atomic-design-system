import type { ButtonHTMLAttributes, HTMLAttributes, InputHTMLAttributes, ReactNode } from "react";
import { cx } from "./cx";
import { CheckIcon } from "./icons";

/* Buttons */
export type ButtonVariant = "primary" | "ink" | "tonal" | "neutral" | "ghost" | "danger" | "danger-fill";
const variantClass: Record<ButtonVariant, string> = {
  primary: "btn-blue", ink: "btn-p", tonal: "btn-t", neutral: "btn-s", ghost: "btn-g", danger: "btn-danger", "danger-fill": "btn-df",
};
export interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  /** Use `primary` once per view. */
  variant?: ButtonVariant;
  size?: "xs" | "sm" | "md" | "lg";
  /** Square button holding only an icon; give it an aria-label. */
  icon?: boolean;
  loading?: boolean;
}
export function Button({ variant = "neutral", size = "md", icon, loading, className, children, type = "button", ...rest }: ButtonProps) {
  return (
    <button type={type} aria-busy={loading || undefined} className={cx("btn", variantClass[variant], size !== "md" && size, icon && "icon", loading && "is-loading", className)} {...rest}>
      {children}
    </button>
  );
}

export interface IconButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  "aria-label": string;
  active?: boolean;
  small?: boolean;
}
export function IconButton({ active, small, className, type = "button", ...rest }: IconButtonProps) {
  return <button type={type} aria-pressed={active} className={cx("iconbtn", active && "on", small && "sm", className)} {...rest} />;
}

/* Labels */
export type Tone = "blue" | "green" | "amber" | "red" | "indigo";
export interface ChipProps extends HTMLAttributes<HTMLSpanElement> { tone?: Tone | "line"; small?: boolean }
export function Chip({ tone, small, className, ...rest }: ChipProps) {
  return <span className={cx("tk-chip", tone && `tk-chip--${tone}`, small && "tk-chip--sm", className)} {...rest} />;
}

export function Keycap({ className, ...rest }: HTMLAttributes<HTMLElement>) {
  return <kbd className={cx("kc", className)} {...rest} />;
}
/** Renders "Ctrl+Shift+N" as three caps. */
export function Shortcut({ keys }: { keys: string }) {
  return <span className="hstack">{keys.split("+").map((k) => <Keycap key={k}>{k}</Keycap>)}</span>;
}

/* Status */
export interface DotProps extends HTMLAttributes<HTMLSpanElement> { tone?: "green" | "brand" | "amber" | "red" | "hollow"; pulse?: boolean }
export function Dot({ tone = "green", pulse, className, ...rest }: DotProps) {
  return <span aria-hidden className={cx("tk-dot", `tk-dot--${tone}`, pulse && "tk-dot--pulse", className)} {...rest} />;
}
export function Spinner({ className, label = "Loading", ...rest }: HTMLAttributes<HTMLSpanElement> & { label?: string }) {
  return <span role="status" aria-label={label} className={cx("tk-spin", className)} {...rest} />;
}

/** The one status grammar for anything that runs. */
export type RunStatus = "running" | "waiting" | "failed" | "done" | "read";
const statusClass: Record<RunStatus, string> = { running: "run", waiting: "wait", failed: "fail", done: "filled", read: "" };
export const statusLabel: Record<RunStatus, string> = { running: "Running", waiting: "Waiting for you", failed: "Failed", done: "Done, unread", read: "Read" };
export function StatusDot({ status, className, ...rest }: HTMLAttributes<HTMLSpanElement> & { status: RunStatus }) {
  return <span role="img" aria-label={statusLabel[status]} className={cx("tx-sdot", statusClass[status], className)} {...rest} />;
}

/* Toggles */
interface ToggleBase extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, "onChange"> {
  checked: boolean;
  onChange?: (checked: boolean) => void;
  "aria-label"?: string;
}
export function Switch({ checked, onChange, className, ...rest }: ToggleBase) {
  return <button type="button" role="switch" aria-checked={checked} className={cx("tk-switch", checked && "on", className)} onClick={() => onChange?.(!checked)} {...rest} />;
}
export function Checkbox({ checked, onChange, className, ...rest }: ToggleBase) {
  return (
    <button type="button" role="checkbox" aria-checked={checked} className={cx("tk-check", checked && "on", className)} onClick={() => onChange?.(!checked)} {...rest}>
      <CheckIcon />
    </button>
  );
}
export interface RadioProps extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, "onSelect"> { checked: boolean; onSelect?: () => void }
export function Radio({ checked, onSelect, className, ...rest }: RadioProps) {
  return <button type="button" role="radio" aria-checked={checked} className={cx("tk-radio", checked && "on", className)} onClick={onSelect} {...rest} />;
}

export interface ProgressProps extends HTMLAttributes<HTMLDivElement> { value: number; tone?: "amber" | "red" }
export function Progress({ value, tone, className, ...rest }: ProgressProps) {
  const v = Math.max(0, Math.min(100, value));
  return (
    <div role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(v)} className={cx("tk-prog", tone && `tk-prog--${tone}`, className)} {...rest}>
      <i style={{ width: `${v}%` }} />
    </div>
  );
}

export interface SegmentedProps<T extends string> {
  options: readonly { value: T; label: ReactNode }[];
  value: T;
  onChange: (value: T) => void;
  large?: boolean;
  className?: string;
  "aria-label"?: string;
}
export function Segmented<T extends string>({ options, value, onChange, large, className, ...rest }: SegmentedProps<T>) {
  return (
    <div role="radiogroup" className={cx("tk-seg", large && "lg", className)} {...rest}>
      {options.map((o) => (
        <button key={o.value} type="button" role="radio" aria-checked={o.value === value} className={cx(o.value === value && "on")} onClick={() => onChange(o.value)}>
          {o.label}
        </button>
      ))}
    </div>
  );
}

/* Inputs */
export interface FieldProps extends InputHTMLAttributes<HTMLInputElement> {
  label: ReactNode;
  help?: ReactNode;
  helpTone?: "err" | "ok" | "warn";
}
export function Field({ label, help, helpTone, className, ...input }: FieldProps) {
  return (
    <label className={cx("tk-field", className)}>
      <span className="tk-lbl">{label}</span>
      <input className="tk-inp" aria-invalid={helpTone === "err" || undefined} {...input} />
      {help && <span className={cx("tk-help", helpTone && `tk-help--${helpTone}`)}>{help}</span>}
    </label>
  );
}

/* Surfaces */
export function Card({ padded = true, className, ...rest }: HTMLAttributes<HTMLDivElement> & { padded?: boolean }) {
  return <div className={cx("tk-card", padded && "pad", className)} {...rest} />;
}
export interface NoticeProps extends HTMLAttributes<HTMLDivElement> { tone?: "blue" | "green" | "amber" | "red"; icon?: ReactNode }
export function Notice({ tone = "blue", icon, className, children, ...rest }: NoticeProps) {
  return (
    <div role={tone === "red" ? "alert" : "status"} className={cx("tk-notice", `tk-notice--${tone}`, className)} {...rest}>
      {icon}
      <div className="grow">{children}</div>
    </div>
  );
}

export function List({ className, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return <div className={cx("tk-list", className)} {...rest} />;
}
export interface ListItemProps extends Omit<HTMLAttributes<HTMLDivElement>, "title"> {
  title: ReactNode; detail?: ReactNode; meta?: ReactNode; icon?: ReactNode; iconTone?: Tone | "brand"; active?: boolean;
}
export function ListItem({ title, detail, meta, icon, iconTone, active, className, ...rest }: ListItemProps) {
  return (
    <div className={cx("tk-li", active && "on", className)} {...rest}>
      {icon && <span className={cx("tk-ico", iconTone && `tk-ico--${iconTone}`)}>{icon}</span>}
      <div className="body"><div className="t">{title}</div>{detail && <div className="d">{detail}</div>}</div>
      {meta && <span className="m">{meta}</span>}
    </div>
  );
}
export function SettingRow({ title, detail, children, className }: { title: ReactNode; detail?: ReactNode; children?: ReactNode; className?: string }) {
  return (
    <div className={cx("tk-setrow", className)}>
      <div className="body"><div className="t">{title}</div>{detail && <div className="d">{detail}</div>}</div>
      {children}
    </div>
  );
}

export function EmptyState({ title, children, action, className }: { title: ReactNode; children?: ReactNode; action?: ReactNode; className?: string }) {
  return <div className={cx("tk-empty", className)}><h4>{title}</h4>{children && <p>{children}</p>}{action}</div>;
}
