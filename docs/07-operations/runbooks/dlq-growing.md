# Runbook: DLQ depth > 0
1. Identify queue (ingest or whatsapp-inbound) and sample 5 messages.
2. Classify: schema/validation error, transient dependency failure, or poison message.
3. Fix cause (code or data). Redrive messages from DLQ after fix; delete true poison messages with a note.
4. Confirm DLQ depth returns to 0 and add a regression test.
