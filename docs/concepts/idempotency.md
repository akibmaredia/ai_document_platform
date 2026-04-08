# Idempotency

## What it is
An operation is idempotent if running it more than once does not create harmful duplicate side effects.

## Why it matters
Distributed systems retry.
Workers retry.
Network calls fail and run again.

If the system is not idempotent, retries can create:
- duplicate documents
- duplicate jobs
- duplicated chunk rows
- confusing operational state

## Where it matters in this project
- remote file imports
- background job retries
- future re-import and re-sync behavior

## Good v1 goal
You do not need perfect deduplication on day one, but the data model should make it possible to add later without redesigning everything.

