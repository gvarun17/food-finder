# User Stories and Acceptance Criteria

Format: story → acceptance criteria (Given/When/Then). IDs map to PRD requirements.

## Diner
**US-1 (F1,F2,F3)** As a diner, I want to type what I feel like eating so I get matching dishes.
- Given I type "veg biryani under 300 near Madhapur", when I send it, then every result is vegetarian, ≤ ₹300 and in/near Madhapur.
- Given I type in Telugu or Hinglish, then results quality meets the per-language gate ([evaluation plan](../05-quality/evaluation-plan.md)).

**US-2 (F4)** As a diner, I want price, hours and freshness on each result so I can trust it.
- Each card shows dish, price, restaurant, area, open/closed now, "verified N days ago".
- All values come from the database, never from model text.

**US-3 (F5)** As a diner, I want to refine ("cheaper", "no onion", "something else") without restarting.
- Filters from earlier turns persist; diet filters are never silently dropped.

**US-4 (F3)** As a diner with a food allergy or diet, I want hard filtering so I'm never shown a violating dish.
- Diet is a SQL WHERE filter. Items with unknown diet are excluded from a diet-filtered query.

**US-5 (F6)** As a diner, I want to report wrong info in one tap.
- Report creates a record, flags the item, and is visible in the admin queue.

**US-6 (F8)** As a diner, I want to know what is stored about me.
- Consent notice before first chat; privacy policy linked; erasure request path exists.

## Owner (phase 2)
**US-7 (F9)** As an owner, I want to prove I own the restaurant so only I can edit it.
- OTP to registered number plus ownership proof reviewed by admin.

**US-8 (F10)** As an owner, I want to update a price by chat.
- Bot shows a diff and waits for confirm; change applies within 60 s; undo available for 24 h.

**US-9 (F10)** As an owner, I want mistakes to be reversible.
- Every change is audited with before/after; one-tap undo.

## Admin (phase 2)
**US-10 (F12)** As an admin, I want a queue of new restaurants and flagged edits.
- Items show source, licence, diff; approve/reject/rollback is logged.
