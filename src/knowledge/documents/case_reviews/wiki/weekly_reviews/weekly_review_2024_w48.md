# Weekly Retrospective — RETRO-2024-W48

**Document ID:** RETRO-2024-W48
**Version:** 1.0
**Date:** 2024-12-06
**Owner:** Compliance Operations
**Classification:** Internal — Compliance Staff Only

---

## Summary

Week 48 retrospective covering lessons learned from reviewed cases and policy clarifications issued during the review cycle.

## Key Findings

### §3.1 — Expired Document Handling

An expired proof of address is a documentation failure, not a risk-rating trade-off. Do not offset against a low risk score. If the document is expired at the date of submission, the intake must block until a valid replacement is provided.

### §3.2 — Nominee Shareholder Threshold

When shareholding sits just below the 25% beneficial ownership threshold and a nominee arrangement is indicated, request a beneficial-ownership declaration before mechanically applying the threshold. Nominee structures at any level are a red flag per AML Handbook §3.4.

### §3.3 — Sanctions Transliteration Matches

Name transliteration variants (particularly Cyrillic-Latin) cause false positives. A name-only fuzzy match must NOT be cleared without comparing at least one secondary identifying attribute (DOB, nationality, passport number), and the attribute used must be recorded in the review notes.

## Action Items

- [ ] Update intake automation to hard-block expired proof of address (not soft-flag)
- [ ] Add nominee-structure detection to corporate ownership analysis step
- [ ] Enhance sanctions screening to log which secondary identifier was used for dismissal
