# User Flows and Wireframes

Wireframes are described in text here; replace with design-tool exports under `02-design/assets/` when produced.

## Flow 1: Diner finds a dish
1. Landing: one-line promise, language switch (EN/తె/हि), consent notice on first visit.
2. Chat input with example chips ("veg biryani under ₹300").
3. Streaming reply: short sentence + up to 5 restaurant cards, ≤ 2 dishes each.
4. Card tap → restaurant detail (menu items, hours, map link, "report wrong info").
5. Refine via chips (cheaper, near me, open now) or follow-up text.

## Flow 2: Zero results
Say so plainly, explain which soft filter was relaxed (never diet), offer nearby alternatives.

## Flow 3: Report wrong info
Card → Report → pick reason (price, closed, dish missing, other) → thank-you → item flagged.

## Flow 4: Owner update (phase 2)
Message "biryani now 280" → bot shows diff "Chicken biryani ₹260 → ₹280" → Confirm / Cancel → "Done. Undo for 24 h".

## Screen wireframes (text)
```
[Chat]                      [Card]
 ┌──────────────────────┐    ┌──────────────────────────┐
 │ తె | EN | हि          │    │ Paradise-like Name        │
 │ Hi! What do you fancy?│    │ Madhapur · Open now       │
 │ [veg biryani <300]    │    │ Veg Biryani      ₹260     │
 │ ┌──────────────────┐  │    │ Paneer Biryani   ₹290     │
 │ │ card │ card │ …  │  │    │ Verified 6 days ago       │
 │ └──────────────────┘  │    │ [Details] [Report]        │
 │ [__________] [Send]   │    └──────────────────────────┘
 └──────────────────────┘
```
