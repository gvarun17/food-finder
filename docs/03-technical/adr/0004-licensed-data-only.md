# ADR 0004: Licensed data only; Google place_id only
**Status:** Accepted
**Context:** Google Places policy bars storing Places content other than the place_id; scraping delivery/listing platforms violates their terms.
**Decision:** Build data from owner submissions, field survey and open data (OSM after legal review). Store only `place_id` from Google.
**Consequences:** Slower data build; lower legal risk; every row tracks source and licence. Supersedes the earlier plan to seed from Google Places.
