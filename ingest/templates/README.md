# Field-capture templates

How to record a restaurant and its menu in the field. Two tables, linked by `restaurant_key`:

- `restaurants.csv`: one row per restaurant
- `items.csv`: one row per dish

The files here contain **only the header row**. Fill the same columns in a spreadsheet (Google Sheets or Excel), export each tab as CSV (UTF-8) and save it in the git-ignored `data/` folder as `data/restaurants.csv` and `data/items.csv`.
**Never commit real captured data.** `examples/` holds clearly fake rows that show the format.

Column names match the planned database columns ([data model](../../docs/03-technical/data-model.md)), so loading later (issue #18) is one-to-one.

## Rules that apply everywhere
- Unknown stays unknown. If you are not sure whether a dish is veg, write `unknown`. Never guess.
- Prices are whole rupees, no symbols: `260`, not `Rs 260/-`.
- Dates are `YYYY-MM-DD`.
- Fixed-value columns accept only the listed values, in lowercase.
- Semicolon (`;`) separates multiple values inside one cell.

## `restaurants` columns (in this order)

| Column | Required | Rule / allowed values |
|---|---|---|
| `restaurant_key` | yes | Unique text id: lowercase area and name joined by hyphens, no spaces. Example: `madhapur-spice-tiffins` |
| `name` | yes | English name as on the signboard |
| `name_te` | no | Telugu name if the signboard has one |
| `area` | yes | One consistent spelling per area, for example `madhapur` |
| `address` | yes | Street address as you would give it to a taxi driver |
| `lat`, `lng` | no | Only if you measure it yourself with your phone GPS at the entrance. **Do not copy coordinates from Google Maps** (its terms limit storing them) |
| `phone` | no | Business phone printed on the menu or signboard |
| `cuisines` | yes | Semicolon-separated from: `hyderabadi`, `biryani`, `south-indian`, `north-indian`, `chinese`, `street-food`, `bakery-dessert`, `cafe`, `fast-food`, `other` |
| `price_band` | yes | `budget` (up to Rs 250 per person), `mid` (Rs 251 to 600), `premium` (above Rs 600) |
| `hours` | yes | See hours format below |
| `status` | yes | Always `draft` when captured |
| `source` | yes | `field_survey` or `owner_submission` |
| `licence` | yes | `own_survey_with_permission` or `owner_granted` |
| `permission_given_by` | yes | Name and role of the person who said yes (owner, manager) |
| `permission_date` | yes | `YYYY-MM-DD` |
| `permission_method` | yes | `verbal`, `written` or `whatsapp` |
| `captured_by` | yes | Your name |
| `captured_at` | yes | `YYYY-MM-DD` |
| `verified_at` | yes | `YYYY-MM-DD` the menu was last confirmed (same as `captured_at` on capture) |
| `notes` | no | Anything unusual, for example `partial menu`, `closed Tuesdays` |

### Hours format
24-hour clock. Days are `Mon Tue Wed Thu Fri Sat Sun`. Use a hyphen for a day range or a time range. Separate several time ranges with commas and several day groups with semicolons.

- `Mon-Sun 11:00-23:00`
- `Mon-Fri 11:00-15:00,18:00-23:00; Sat-Sun 11:00-23:00`
- A closed day: `Tue closed`
- Past midnight: `Fri 18:00-02:00` means it closes at 2 am on Saturday.

## `items` columns (in this order)

| Column | Required | Rule / allowed values |
|---|---|---|
| `restaurant_key` | yes | Must match a row in `restaurants` exactly |
| `item_key` | yes | `restaurant_key` + `/` + dish name in lowercase with spaces replaced by hyphens, for example `madhapur-spice-tiffins/veg-biryani`. Filled by a spreadsheet formula. Test cases (issue #6) refer to dishes by this key |
| `name` | yes | Dish name in English spelling, as on the menu |
| `name_te` | no | Telugu name if the menu has one |
| `description` | no | Short description from the menu |
| `price_inr` | yes | Whole number. Dine-in price on the menu |
| `diet` | yes | `veg`, `non-veg`, `egg` or `unknown` |
| `spice_level` | yes | `mild`, `medium`, `hot` or `unknown` |
| `course` | yes | `starter`, `main`, `rice`, `bread`, `dessert`, `beverage`, `snack`, `combo` or `other` |
| `is_available` | yes | `yes` or `no` |
| `tags` | no | Semicolon-separated free words, for example `biryani;chicken` |
| `notes` | no | Anything unusual |

Half and full portions are separate rows with the portion in the name: `Chicken Biryani (Half)`, `Chicken Biryani (Full)`.

## Spreadsheet setup (Google Sheets)
1. Two tabs named `restaurants` and `items`; paste the header rows.
2. Add dropdowns (Data, Data validation) to the fixed-value columns: `diet`, `spice_level`, `course`, `is_available`, `source`, `licence`, `permission_method`, `price_band`, `status`.
3. In `items`, fill `item_key` with a formula (adjust the cell letters to your columns): `=A2&"/"&LOWER(SUBSTITUTE(TRIM(C2)," ","-"))`
4. Format `price_inr` as a plain number and `hours` as plain text. Freeze the header row.
5. Export: File, Download, CSV, once per tab. Check that Telugu text looks right and that the headers match these templates:
   `diff <(head -1 ingest/templates/items.csv) <(head -1 ~/Downloads/items.csv)`

The test `tests/test_capture_templates.py` keeps these templates, the rules and the examples consistent.

## Faster capture: read menu photos with a model
Instead of typing every dish, photograph the menu (with the owner's permission, see the [permission note](../../docs/04-security-compliance/permission-note.md)) and let a Claude vision model draft `items.csv` rows.

```
export ANTHROPIC_API_KEY=sk-ant-...        # from console.anthropic.com
uv run python -m ingest.menu_reader \
    --restaurant-key madhapur-spice-tiffins \
    --images photos/menu1.jpg photos/menu2.jpg \
    --out data/items.csv
```

- Several photos of one restaurant go in one run. Duplicate dishes across photos are merged.
- Photo tips: flat, even light, no glare, one menu page per photo, text filling the frame, upright.
- The model copies only printed text. `diet` and `spice_level` stay `unknown` unless the menu shows a mark or word. Never infer them from the dish name.
- Anything unreadable or doubtful gets `REVIEW:` at the start of `notes`, and an unreadable price is left blank. Search the file for `REVIEW:`.
- **A person must check every price and every diet value against the real menu**, then delete the `REVIEW:` text and the `[source: ...]` note. A model can misread a digit without flagging it.
- The restaurant row (`restaurants.csv`, permission fields included) is still filled in by hand. Photos do not replace the permission step.
- Photos stay on your computer and in `data/` (git-ignored). Each photo is sent to the Anthropic API for reading; do not send photos you lack permission to use.
- Cost: a few photos of one menu cost a few cents of API usage. This is billed to the API key, separately from a claude.ai subscription.
