import type { SVGProps } from "react";

const base = { viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", strokeWidth: 1.7, strokeLinecap: "round", strokeLinejoin: "round", "aria-hidden": true } as const;

export const MinimiseIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} {...p}><path d="M6 12h12" /></svg>;
export const MaximiseIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} {...p}><rect x="6" y="6" width="12" height="12" rx="1.5" /></svg>;
export const RestoreIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} {...p}><rect x="5" y="8" width="11" height="11" rx="1.5" /><path d="M8 8V6.5A1.5 1.5 0 0 1 9.5 5h8A1.5 1.5 0 0 1 19 6.5v8a1.5 1.5 0 0 1-1.5 1.5H16" /></svg>;
export const CloseIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} {...p}><path d="M6 6l12 12M18 6 6 18" /></svg>;
export const CheckIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} strokeWidth={2.4} {...p}><path d="m5 12.5 4.5 4.5L19 7.5" /></svg>;
export const ChevronDownIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} {...p}><path d="m7 10 5 5 5-5" /></svg>;
export const SendIcon = (p: SVGProps<SVGSVGElement>) => <svg {...base} strokeWidth={2} {...p}><path d="M12 19V5M6 11l6-6 6 6" /></svg>;
