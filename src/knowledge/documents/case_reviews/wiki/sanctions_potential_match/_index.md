# Wiki: Sanctions Fuzzy Match

**Document ID:** WIKI-SANC-001
**Version:** 1.0
**Last Updated:** 2024-12-06
**Owner:** Compliance Operations
**Classification:** Internal — Compliance Staff Only

---

## Policy References

- **PRO-SAN-001 §3.1** — Name matching uses fuzzy algorithms; a match score alone does not confirm identity.
- **PRO-SAN-001 §3.3** — Match scoring: 95-100% = strong match, 80-94% = potential match, <80% = weak match.
- **PRO-SAN-001 §5.1** — Confirmed or strong match (95%+): freeze account activity, escalate to MLRO within 24 hours.
- **PRO-SAN-001 §5.2** — Potential match (80-94%): enhanced verification required using secondary identifiers (DOB, nationality, address). Must resolve within 48 hours or treat as confirmed.
- **CDD Guidelines §5.1** — Screening must cross-reference at least two independent data points beyond the name.
- **CDD Guidelines §5.2** — When match score is 80-94%, compare DOB, nationality, passport number, and known aliases before clearing.
- **AML Handbook §6.1** — Prohibited activities include processing transactions for sanctioned individuals; penalties include criminal liability.
- **RETRO-2024-W48 §3.3** — Name transliteration variants cause false positives. A name-only fuzzy match must NOT be cleared without a second identifying attribute, and the attribute used must be recorded.

## Decision Pattern

### Match Score Triage

| Score Range | Classification | Required Action | Timeline |
|------------|---------------|-----------------|----------|
| 95-100% | Strong match | Freeze activity; escalate to MLRO | Immediate (24h) |
| 80-94% | Potential match | Enhanced verification with secondary identifiers | 48 hours to resolve |
| 70-79% | Weak match | Document comparison; clear if secondary attributes diverge | 5 business days |
| <70% | Noise | Log and dismiss with reason | Same day |

### Secondary Identifier Comparison Protocol

When resolving a potential match, compare ALL available secondary identifiers:

1. **Date of birth** — Exact match required. Same year but different day/month → inconclusive (do not clear on DOB alone)
2. **Nationality** — Same nationality is necessary but not sufficient for confirmation
3. **Aliases / transliterations** — Check all known aliases; Cyrillic-Latin transliteration creates common false positives (e.g., Petrov/Pietrov, Mikhail/Michail/Mikail)
4. **Address / country of residence** — Different country of residence is a strong differentiator
5. **Occupation / role** — Compare against the designated reason on the sanctions list

A match is dismissed when **at least two** secondary identifiers clearly diverge from the listed individual. Record which identifiers were compared and the conclusion.

## Case Records

| Case | ID | Summary |
|------|----|---------|
| [Example 1: Russian National — Potential Match (82%), Escalated](case_SANC-001.md) | CASE-SANC-001 | Example 1: Russian National — Potential Match (82%), Escalated |
| [Example 2: Transliteration False Positive — Cleared](case_SANC-002.md) | CASE-SANC-002 | Example 2: Transliteration False Positive — Cleared |
| [Example 3: Common Name Match — Cleared After Verification](case_SANC-003.md) | CASE-SANC-003 | Example 3: Common Name Match — Cleared After Verification |

## Common Pitfalls

- :x: Clearing a potential match based on name spelling differences alone (transliterations can produce multiple valid spellings)
- :x: Treating same DOB year with different day/month as sufficient to dismiss
- :x: Failing to record which secondary identifiers were used to clear a match
- :x: Exceeding the 48-hour resolution window without escalation
- :white_check_mark: Comparing at least two secondary identifiers and documenting the comparison
- :white_check_mark: Escalating when the customer's business sector matches the sanctions designation reason
- :white_check_mark: Logging the full transliteration analysis when common-name matches occur
