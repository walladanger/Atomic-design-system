import { useEffect, useId, useRef } from "react";
import type { ButtonHTMLAttributes, HTMLAttributes, ReactNode } from "react";
import { cx } from "./cx";
import { CheckIcon } from "./icons";

export interface ModalProps {
  open: boolean;
  onClose: () => void;
  title: ReactNode;
  children?: ReactNode;
  /** Buttons, right-aligned. Put the confirm button last. */
  actions?: ReactNode;
  tone?: "default" | "warn" | "danger";
  className?: string;
}
/** A confirmation dialog over the scrim. Escape and a scrim click close it. */
export function Modal({ open, onClose, title, children, actions, tone = "default", className }: ModalProps) {
  const id = useId();
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const prev = document.activeElement as HTMLElement | null;
    ref.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    document.addEventListener("keydown", onKey);
    return () => { document.removeEventListener("keydown", onKey); prev?.focus(); };
  }, [open, onClose]);
  if (!open) return null;
  return (
    <div className="atomic-scrim" onMouseDown={(e) => e.target === e.currentTarget && onClose()}
      style={{ position: "fixed", inset: 0, background: "var(--scrim)", display: "grid", placeItems: "center", zIndex: 1000 }}>
      <div ref={ref} tabIndex={-1} role="dialog" aria-modal="true" aria-labelledby={id}
        className={cx("tk-modal", tone !== "default" && `tk-modal--${tone}`, className)} style={{ position: "static" }}>
        <h4 id={id}>{title}</h4>
        {typeof children === "string" ? <p>{children}</p> : children}
        {actions && <div className="acts">{actions}</div>}
      </div>
    </div>
  );
}

export function Popover({ heading, className, children, ...rest }: HTMLAttributes<HTMLDivElement> & { heading?: ReactNode }) {
  return (
    <div role="menu" className={cx("tk-pop", className)} {...rest}>
      {heading && <div className="tk-pop-h">{heading}</div>}
      {children}
    </div>
  );
}
export interface MenuItemProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  label: ReactNode; detail?: ReactNode; leading?: ReactNode; selected?: boolean; danger?: boolean;
}
export function MenuItem({ label, detail, leading, selected, danger, className, type = "button", ...rest }: MenuItemProps) {
  return (
    <button type={type} role="menuitemradio" aria-checked={selected} className={cx("tk-mi", selected && "on", danger && "tk-mi--danger", className)} {...rest}>
      {leading}
      <div className="body"><div className="t">{label}</div>{detail && <div className="d">{detail}</div>}</div>
      {selected && <span className="r"><CheckIcon /></span>}
    </button>
  );
}
export const MenuSeparator = () => <div role="separator" className="tk-sep" />;

export function Tooltip({ className, ...rest }: HTMLAttributes<HTMLSpanElement>) {
  return <span role="tooltip" className={cx("tk-tip", className)} {...rest} />;
}

/** A vendor logo on the neutral disc. Never tint it with the vendor's colour. */
export interface ProviderMarkProps extends HTMLAttributes<HTMLSpanElement> {
  src: string; name: string; size?: "xs" | "sm" | "md" | "lg";
}
export function ProviderMark({ src, name, size = "md", className, ...rest }: ProviderMarkProps) {
  return (
    <span className={cx("logo", size !== "md" && `logo--${size}`, className)} title={name} {...rest}>
      <img src={src} alt={name} />
    </span>
  );
}
