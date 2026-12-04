# Accessibility Requirements

Target: **WCAG 2.1 AA**.
- Text contrast ≥ 4.5:1; large text ≥ 3:1; don't rely on color alone (veg/non-veg also uses icon/label).
- Full keyboard operation; visible focus; logical order.
- Chat stream announced via `aria-live="polite"`; cards are landmarks/lists with labels.
- Touch targets ≥ 44×44 px; respects reduced motion.
- Telugu and Devanagari fonts render correctly; text resizes to 200%.
- Forms have labels and errors tied to fields.

**Checks:** automated (axe) in CI; manual keyboard + screen-reader pass (TalkBack, VoiceOver) before pilot.
