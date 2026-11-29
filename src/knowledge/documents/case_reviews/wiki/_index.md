# Compliance Review Wiki — Topic Index

**Document ID:** WIKI-INDEX-001
**Version:** 2.0
**Last Updated:** 2024-12-06
**Owner:** Compliance Operations
**Classification:** Internal — Compliance Staff Only

---

This wiki supplements the weekly retrospectives (RETRO-*) with evergreen decision guidance organized by scenario type. Each scenario has its own folder containing an overview index and individual case records that the AI agent retrieves during reviews.

## Scenarios

| Slug | Title | Description |
|------|-------|-------------|
| [expired_documents](expired_documents/_index.md) | Expired / Near-Expiry Documents | Handling identity documents that are expired or approaching expiry at submission time |
| [sanctions_potential_match](sanctions_potential_match/_index.md) | Sanctions Fuzzy Match | Evaluating potential sanctions list matches, including transliteration and common-name false positives |
| [pep_with_mitigants](pep_with_mitigants/_index.md) | PEP with Mitigating Factors | Assessing Politically Exposed Persons who present strong risk mitigants (cooling-off period, documented wealth) |
| [cross_border_corporate](cross_border_corporate/_index.md) | Cross-Border Corporate Structures | Reviewing corporate customers with multi-jurisdiction operations and complex ownership |
| [rejection_grounds](rejection_grounds/_index.md) | Grounds for Rejection | When and how to reject — mandatory triggers, case examples, and STR referral criteria |
| [false_positive_resolution](false_positive_resolution/_index.md) | False Positive Resolution | Resolving sanctions and PEP screening hits — evidence-based dismissal thresholds and secondary identifiers |
| [unusual_transaction_patterns](unusual_transaction_patterns/_index.md) | Unusual Transaction Patterns | ML/TF typologies (layering, TBML, structuring, shell companies), red flags, and onboarding risk assessment |

## Weekly Reviews

| File | Description |
|------|-------------|
| [weekly_review_2024_w48](weekly_reviews/weekly_review_2024_w48.md) | Week 48 retrospective — lessons learned and policy clarifications |

## How to Use

- **Analysts:** Reference these pages when encountering a scenario type for the first time, or when the AI agent cites a wiki page in its reasoning.
- **AI Agent:** These pages are chunked and ingested into the RAG knowledge base. The agent retrieves relevant sections via `search_policy` and `search_precedent` tools.
- **Compliance Officers:** Review and update pages quarterly, or when policy changes affect the decision patterns documented here.

## Maintenance

New entries are added via the `wiki_builder` module, which auto-categorizes closed cases and generates draft wiki entries for human review before publication. See `src/knowledge/wiki_builder.py`.

### Folder Structure

```
wiki/
  _index.md                          ← this file
  <scenario_slug>/
    _index.md                        ← scenario overview: policy refs, decision pattern, case summaries
    case_<ID>.md                     ← individual case records
  weekly_reviews/
    weekly_review_<year>_w<week>.md   ← weekly retrospectives
```
