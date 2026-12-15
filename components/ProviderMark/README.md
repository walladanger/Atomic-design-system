# ProviderMark

Vendor marks in a neutral disc; never a vendor colour. The provider-agnostic rule of Atomic design system.

- A provider is shown by its own mark inside `.logo`: a 30px disc on `badge` with an inset `badge-ring`; the mark fills 74%. Sizes `logo--xs` 18, `logo--sm` 22, `logo--lg` 44.
- Never recolour a mark, and never take a vendor colour into the UI: no orange for one provider, green for another. Status, selection and focus always use the Atomic design system tokens.
- No mark yet? Use `tk-ico tk-ico--mark` with the provider's initial.
- Copy is provider-neutral: "model", "provider", "API key"; name a vendor only where the user picked it.
