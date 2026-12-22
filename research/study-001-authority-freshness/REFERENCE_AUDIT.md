# Study 001 reference audit

**Checked:** 2026-12-22  
**Scope:** bibliographic identity and publication metadata, not a systematic literature review.

## Verified against primary or publisher/authoritative sources

| Key | Verification | Primary source |
|---|---|---|
| `lilienthal2025mindthegap` | Title and authors match the PDF. The paper is hosted in the NeurIPS 2025 Machine Learning for Systems workshop proceedings. | https://mlforsystems.org/assets/papers/neurips2025/paper25.pdf |
| `shi2025progent` | Current title, author list, version history, and arXiv identifier match the arXiv record (v3, revised 14 May 2026). | https://arxiv.org/abs/2504.11703 |
| `syros2026saga` | Title and author list match the NDSS 2026 paper page; DOI matches the proceedings PDF. | https://www.ndss-symposium.org/ndss-paper/saga-a-security-architecture-for-governing-ai-agentic-systems/ |
| `south2025authenticateddelegation` | Title, author list, and date match the MIT Media Lab publication page; arXiv record also matches. | https://www-prod.media.mit.edu/publications/authenticated-delegation-and-authorized-ai-agents/ |
| `park2004uconabc` | DOI and journal metadata correspond to the established UCONABC article. | https://doi.org/10.1145/984334.984339 |
| `ferraiolo2016sp800178` | NIST publication page confirms authors, report number, publication date, and DOI. | https://www.nist.gov/publications/comparison-attribute-based-access-control-abac-standards-data-service-applications-0 |
| `asd2026agenticguidance` | Official guidance page confirms title, 1 May 2026 publication date, 11 Dec 2026 review date, and multi-agency authorship. | https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services |

## Scope and interpretation cautions

- This is a targeted metadata check, not a systematic review, citation-chaining exercise, or independent assessment of each paper's methods.
- The *Mind the Gap* paper is direct related work on agent TOCTOU. Study 001's scope is narrower: authorization grants, revocation, policy state, and aggregate constraints in a bounded reference model.
- Progent is related work on least-privilege policy enforcement for agent tool calls; Study 001 does not reproduce its benchmarks or compare against its implementation.
- SAGA concerns lifecycle governance, identity, and inter-agent access control; it is not treated as a direct evaluation baseline.
- Authenticated delegation work concerns identity, delegation, and accountability; it does not establish the specific finite semantics tested here.
- UCONABC and NIST ABAC material establish that dynamic usage control and attribute-based policy enforcement are longstanding topics. Study 001 does not claim to invent these concepts.
- The ASD/ACSC multi-agency guidance is practitioner guidance, not a peer-reviewed experimental result.

## Still required before submission

1. Independent reviewer verifies each citation against the full source and confirms that the manuscript's characterization is fair.
2. Check for later versions, corrections, and canonical publisher metadata at submission time.
3. Complete a documented systematic search and citation-chain review before making a novelty or priority claim.
4. Confirm the repository's BibTeX is accepted by the intended citation toolchain.

No claim of peer review, systematic coverage, or novelty is made by this audit.
