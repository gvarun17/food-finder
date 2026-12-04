# Phase 2: Owners and WhatsApp

**Duration:** weeks 9–14 · **Issues:** not created yet. Create them when Phase 1 is nearly done, using what the pilot taught us.

## Goal
Restaurants keep their own menus and prices fresh by chatting, so data freshness stops depending on us visiting each restaurant.

## What owners can do at the end
- Prove they own the restaurant (OTP to the registered number plus ownership proof reviewed by an admin)
- Message a change such as "biryani now 280"
- See exactly what will change, confirm it, and see it live within 60 seconds
- Undo any change within 24 hours
- Get a weekly nudge to confirm the menu is still right

## What admins can do
Review new restaurants and flagged edits, roll back bad changes, suspend abusive accounts. Every action is logged.

## What we build
| Area | What it delivers | Design |
|---|---|---|
| Identity and owner updates | Verification, propose → confirm → apply → audit → undo, row-level security so owners only touch their own restaurant | [C9](../../03-technical/diagrams/C9_identity_owner_admin.png) |
| WhatsApp channel | Signature-verified webhook, queue, sender with retry, opt-in and STOP handling, per-message cost meter | [C8](../../03-technical/diagrams/C8_whatsapp.png) |
| Admin console | Review queue, rollback, bans, MFA | [C9](../../03-technical/diagrams/C9_identity_owner_admin.png) |
| Safety controls | Anomaly limits (for example a price change over 50%, bulk edits go to review) | [threat model](../../04-security-compliance/threat-model.md) |

## Why WhatsApp is for owners first
From October 1, 2026 WhatsApp replies are charged per delivered message. Owners send few messages with high value, so cost is predictable. Diners stay on web chat (see [ADR 0005](../../03-technical/adr/0005-web-first-whatsapp-for-owners.md)).

## Done when (exit criteria)
- [ ] An owner's price change is visible to diners within 60 seconds
- [ ] Zero unauthorized edits in security testing
- [ ] Undo and audit verified end to end
- [ ] Independent security review passed before owner writes go live
- [ ] WhatsApp cost per owner per month measured

## Biggest risks
Owner impersonation and sabotage, owners not adopting chat, WhatsApp costs. Mitigations: verification, row-level security, audit and undo, anomaly limits.
