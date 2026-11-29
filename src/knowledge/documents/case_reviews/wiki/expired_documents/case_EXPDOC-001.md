# Example 1: Near-Expiry Passport — Approved Conditionally

**Case Record ID:** CASE-EXPDOC-001
**Scenario:** Expired / Near-Expiry Documents
**Parent Document:** WIKI-EXPDOC-001

---

### Example 1: Near-Expiry Passport — Approved Conditionally

- **Profile:** Singaporean financial analyst (KYC-2024-006 pattern), passport expiring in ~7 weeks
- **AI Decision:** Approve (standard CDD) — passport valid at submission, flagged as doc_issue
- **Human Decision:** Approve with condition: "Request updated passport upon renewal before 2024-11-19"
- **Key Finding:** Missing Category C (tax document) triggered conditional intake with risk +1, but overall risk remained low (score 6/15)
- **Lesson:** Near-expiry is a monitoring item, not a blocking deficiency. The condition ensures the file stays compliant post-approval.
