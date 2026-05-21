# Task C — Xero API Questions

## C1. How would you prove that our Xero API connection is working before checking invoices?

Before touching invoice data, I would verify the integration end-to-end at the **connection and authorization layer**:

1. **OAuth token health**
   - Confirm we have a valid access token (not expired) and, if needed, refresh it successfully with the stored refresh token.
   - Decode or inspect token metadata (expiry, scopes/permissions) to ensure accounting scopes are granted.

2. **`GET /connections`**
   - Call the [Connections endpoint](https://developer.xero.com/documentation/api/accounting/overview) to confirm the tenant is linked and the app can see at least one authorized organisation.
   - Validate the expected `tenantId` is present in the response.

3. **Lightweight authenticated ping**
   - Call a low-risk, read-only endpoint such as `GET /Organisation` for the target tenant.
   - A `200` response with organisation metadata proves: credentials are valid, tenant access works, and the Accounting API is reachable.

4. **Operational checks**
   - Log correlation IDs / `xero-correlation-id` for support.
   - Record latency and HTTP status in monitoring so failures are visible before invoice sync jobs run.

Only after these checks pass would I proceed to invoice retrieval.

---

## C2. If `/connections` works but `GET /Invoices` fails, what would you check?

`/connections` succeeding means OAuth and tenant linking are fine; the failure is likely **scope, tenant context, request shape, or invoice-specific permissions**.

I would check:

1. **Required headers**
   - `Authorization: Bearer <access_token>`
   - `xero-tenant-id: <tenantId from /connections>`
   - Correct `Accept: application/json`

2. **OAuth scopes**
   - Invoice reads typically require accounting read scope (e.g. `accounting.transactions.read` or broader `accounting.transactions` depending on app setup).
   - Re-authorize if scopes were upgraded after the original consent.

3. **Endpoint URL and API version**
   - Base URL: `https://api.xero.com/api.xro/2.0/Invoices`
   - Typos, wrong environment, or missing `/api.xro/2.0` prefix.

4. **Query parameters**
   - Invalid `where`, `order`, or `page` filters can cause `400`.
   - Overly restrictive filters returning empty vs actual error — inspect response body.

5. **Tenant mismatch**
   - Token may be valid but `xero-tenant-id` points to a different org than expected.

6. **Rate limits / plan limits**
   - `429` vs `403` vs `401` — each implies different handling (see C5).

7. **Xero status and app config**
   - Check [Xero status page](https://status.developer.xero.com/) and app redirect URI / client ID alignment.

8. **Response body**
   - Xero returns structured validation errors; log full payload, not just status code.

---

## C3. What endpoint would you call to check invoices?

Use the Accounting API **Invoices** collection endpoint:

```
GET https://api.xero.com/api.xro/2.0/Invoices
```

With headers:

```
Authorization: Bearer <access_token>
xero-tenant-id: <tenant_id>
Accept: application/json
```

Common optional query params:

- `where=Status=="AUTHORISED"` — filter by status
- `order=Date DESC`
- `page=1` — pagination

For a minimal smoke test, a plain `GET /Invoices` with no filter (or a small `page` size) is enough to confirm read access.

Reference: [Xero Invoices API](https://developer.xero.com/documentation/api/accounting/invoices)

---

## C4. How would you check one specific invoice?

Retrieve a single invoice by its Xero invoice ID:

```
GET https://api.xero.com/api.xro/2.0/Invoices/{InvoiceID}
```

Or by invoice number if that is what we store locally:

```
GET https://api.xero.com/api.xro/2.0/Invoices?where=InvoiceNumber=="INV-001"
```

Steps:

1. Resolve the identifier we store (Xero `InvoiceID` GUID vs `InvoiceNumber`).
2. Send the GET with the same auth headers and correct `xero-tenant-id`.
3. Assert `200`, parse `Invoices[0]` (for where query) or the single invoice object.
4. Compare key fields (status, total, contact, line items) against our system record.

If the invoice is missing, distinguish **404 / empty result** (deleted, wrong tenant, wrong ID) from permission errors.

---

## C5. If the invoice API returns 429, how should the backend handle it?

HTTP **429 Too Many Requests** means we hit Xero rate limits. The backend should **back off and retry safely**, not fail the whole sync permanently.

Recommended handling:

1. **Read rate-limit headers**
   - Inspect `Retry-After`, `X-Rate-Limit-Problem`, `X-Minutely-Remaining`, etc., when present.

2. **Exponential backoff with jitter**
   - Retry after increasing delays (e.g. 1s → 2s → 4s … capped).
   - Add random jitter to avoid thundering herd across workers.

3. **Limit retries**
   - Max attempts (e.g. 5); then mark job as deferred/failed with alert.

4. **Queue and throttle**
   - Push invoice fetches onto a rate-limited job queue.
   - Enforce per-tenant/per-app concurrency limits globally.

5. **Idempotency**
   - Retries must not duplicate side effects (reads are safe; writes need idempotency keys).

6. **Observability**
   - Metric: 429 count, retry success rate, queue depth.
   - Alert if sustained 429s indicate we need higher limits or batching.

7. **User-facing behaviour**
   - Return a graceful “temporarily unavailable, try again” for synchronous requests.
   - For background sync, reschedule rather than dropping data.

8. **Long-term**
   - Batch where possible, cache invoice lists, use webhooks for changes instead of polling aggressively.
   - Request a rate-limit increase from Xero if legitimately needed.
