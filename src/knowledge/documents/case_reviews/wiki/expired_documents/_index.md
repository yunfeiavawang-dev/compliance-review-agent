# Wiki: Expired / Near-Expiry Documents

**Document ID:** WIKI-EXPDOC-001
**Version:** 1.0
**Last Updated:** 2024-12-06
**Owner:** Compliance Operations
**Classification:** Internal — Compliance Staff Only

---

## Policy References

- **POL-KYC-001 §3.1** — Individual customers must provide a valid Category A photo ID (passport, national ID, or driver's license). "Valid" means not expired at the date of submission.
- **POL-KYC-001 §3.1** — Category B proof of address must be dated within 3 months of submission.
- **CDD Guidelines §3.3** — Incomplete submissions: a missing critical document blocks the review; a missing non-critical document allows conditional processing with risk score +1.
- **RETRO-2024-W48 §3.1** — An expired proof of address is a documentation failure, not a risk-rating trade-off. Do not offset against a low risk score.

## Decision Pattern

### Document Validity Assessment

| Scenario | Classification | Action |
|----------|---------------|--------|
| Category A ID expired at submission | Critical missing | Block intake; request renewed document |
| Category A ID valid but expires within 30 days | Doc issue (non-critical) | Conditional approval; note to request renewal |
| Category A ID valid but expires within 90 days | Doc issue (flag only) | Proceed normally; flag for follow-up at renewal |
| Category B proof of address > 3 months old | Critical missing (per POL-KYC-001 §3.1) | Block; request fresh document |
| Category C tax document missing | Non-critical | Conditional processing; risk +1 |

### Key Rule

An approaching-expiry document that is still valid at submission date is NOT a critical deficiency. The intake node should flag it as a `doc_issue` and append a monitoring condition, but must not classify it as `critical_missing`.

## Case Records

| Case | ID | Summary |
|------|----|---------|
| [Example 1: Near-Expiry Passport — Approved Conditionally](case_EXPDOC-001.md) | CASE-EXPDOC-001 | Example 1: Near-Expiry Passport — Approved Conditionally |
| [Example 2: Expired Proof of Address — Blocked](case_EXPDOC-002.md) | CASE-EXPDOC-002 | Example 2: Expired Proof of Address — Blocked |
| [Example 3: Corporate Documents Near Expiry](case_EXPDOC-003.md) | CASE-EXPDOC-003 | Example 3: Corporate Documents Near Expiry |

## Common Pitfalls

- :x: Treating a near-expiry (but valid) passport as a critical deficiency and blocking the case
- :x: Accepting an expired proof of address because the customer is low-risk
- :x: Failing to add a monitoring condition for documents expiring within 90 days
- :white_check_mark: Flagging near-expiry as a `doc_issue`, proceeding with conditional approval, and setting a renewal reminder
- :white_check_mark: Blocking intake only when the document is actually expired at submission date
