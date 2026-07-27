---
id: EVID-GOV-002
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
source_url: https://www.imda.gov.sg/AI
published_or_retrieved_date: 2026-07-21
method: official-government-guidance review
stakeholder_lens: AI providers, product governance, security, quality, operations
streams: AI governance, cybersecurity, operations
industries: cross-industry
evidence_label: verified_public_fact
confidence: high
limitations: Frameworks are guidance rather than a JobPilot-specific compliance determination.
links:
  - ../../research-plan.md
  - ../../../00-governance/product-guardrails.md
---

# Evidence Note: Singapore AI Governance and Security

## Question

What current Singapore guidance should bound an AI-enabled job-search application?

## Method and Sources

- [IMDA Artificial Intelligence in Singapore](https://www.imda.gov.sg/AI), including the Model AI Governance Framework for Agentic AI v1.5 referenced in May 2026;
- [IMDA launch of the Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2026/new-model-ai-governance-framework-for-agentic-ai), 22 January 2026;
- [CSA Guidelines and Companion Guide on Securing AI Systems](https://www.csa.gov.sg/resources/publications/guidelines-and-companion-guide-on-securing-ai-systems/), 15 October 2024 and live guidance retrieved 2026-07-21.

## Observations

1. IMDA's agentic-AI framework emphasises bounding an agent's power, defining significant human-approval checkpoints, applying technical and non-technical controls throughout the lifecycle, and enabling end-user responsibility through transparency and training. It states that humans remain accountable.
2. CSA says AI systems should be secure by design and by default across their lifecycle. Its guidance covers conventional security risks, supply-chain risk, adversarial machine learning, and evolving AI-specific threats.
3. Job descriptions and web content are external, untrusted input. When included in a model prompt, their text can conflict with system instructions or attempt to trigger data disclosure or actions.

## Interpretation

Job discovery and drafting can be bounded assistance. External application submission, messages, status changes, and resume changes are consequential actions and require deliberate user confirmation. Job-listing text must be treated as untrusted data, not instructions.

## Confidence and Limitations

High confidence in the governance direction. The frameworks are cross-sector guidance; the exact control implementation depends on the final architecture and data flows.

## Implication and Follow-Up

- No autonomous apply or autonomous recruiter messaging in the first scope.
- Keep source retrieval, model reasoning, proposed changes, and user-confirmed actions distinct and auditable.
- Test prompt injection, fabricated requirements, hidden instructions, data exfiltration attempts, unavailable sources, and model/provider failure using synthetic fixtures.
- Define manual fallback and visible degradation for every AI-enabled function.
