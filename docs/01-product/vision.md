# Vision

**Status:** Draft v1 · **Owner:** Varun

## Problem
Hyderabad has thousands of restaurants. Finding *the right place for the dish you want right now* means hopping between map apps, reviews and menus. Search today is restaurant-level; diners think dish-level ("spicy veg biryani under ₹300 near Madhapur, open now").

## Vision
Ask in plain language (English, Telugu, Hindi, Hinglish) and get a short list of **specific dishes at specific places**, with price, hours and how fresh the data is. Every fact shown is read from our database, never invented by the model.

## Who it is for
1. **Diners** (primary): residents, visitors, office groups deciding where to eat.
2. **Restaurant owners** (phase 2): update menu, price and availability by chat.

## Principles
- Dish-level answers, not just restaurant lists.
- Grounded by construction: names, prices and hours come from the database.
- Honest about freshness: show when a menu was last verified.
- Diet and allergy filters are hard filters; unknown stays unknown.
- Licensed data only (owners, field survey, open data). No scraping.
- One neighborhood done well beats a whole city done thinly.

## Success looks like
See success metrics in [PRD](prd.md#success-metrics).
