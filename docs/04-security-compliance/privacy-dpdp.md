# Privacy and Compliance (DPDP)

**Status:** Engineering draft. **Not legal advice.** Dates and obligations under India's DPDP Rules 2025 were seen in secondary sources; have counsel confirm before launch.

## Data we handle
| Data | Purpose | Basis | Retention (proposed) |
|---|---|---|---|
| Chat messages | Answer and improve quality | Consent | 90 days then delete or anonymize |
| Phone number (owners, WhatsApp users) | Identity, messaging | Consent / contract | While account active; hashed where possible |
| Feedback reports | Data quality | Legitimate use | 1 year |
| Logs | Security, ops | Legitimate use | 30 days, PII scrubbed |
| Restaurant business data | Product | Owner consent / licence | While listed |

## Controls
Consent notice and versioned consent records · data minimization (no precise location stored by default) · access/correction/erasure request workflow (`erasure_requests`) · breach response runbook ([incident response](../07-operations/incident-response.md)) · processor agreements with vendors · region ap-south-1 for primary storage.

## Obligations checklist
- [ ] Privacy notice in plain language (EN/TE/HI)
- [ ] Consent capture before first chat
- [ ] Grievance contact and response SLA
- [ ] Erasure and correction process tested
- [ ] Breach notification procedure
- [ ] Vendor review (Anthropic, Meta, AWS): data use and retention
- [ ] Counsel review of timeline and applicability
