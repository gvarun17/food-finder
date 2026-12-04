# Runbook: Claude API outage or heavy errors
1. Confirm on provider status page and our LLM error-rate panel.
2. App behavior: retry with jitter, then **fallback to template cards** (search results without model text).
3. If prolonged: show banner "Showing results without chat summary"; consider disabling follow-up refinement.
4. After recovery: verify error rate normal; review cost for retry storms.
