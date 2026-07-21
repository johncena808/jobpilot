---
id: EVID-AI-002
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
source_url: https://developers.openai.com/api/docs/guides/your-data
published_or_retrieved_date: 2026-07-21
method: official-provider-documentation review
stakeholder_lens: AI providers, privacy, security, platform operations
streams: AI, privacy, technical feasibility
industries: cross-industry
evidence_label: verified_public_fact
confidence: high
limitations: Provider policies and endpoint behaviour can change and must be revalidated during design and procurement.
links:
  - ../../research-plan.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/ai-provider-review.md
---

# Evidence Note: AI Provider Data Controls

## Question

Can a model provider be assumed to provide a safe, zero-retention destination for resumes and job-search data?

## Method and Sources

Official documentation retrieved 2026-07-21:

- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data);
- [Anthropic commercial-product retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data);
- [Microsoft Foundry data, privacy, and security](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy);
- [Google Cloud generative-AI zero-data-retention guidance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention).

## Observations

| Provider path | Training statement | Default or feature-specific retention signal | Configuration caveat |
|---|---|---|---|
| OpenAI API | API data is not used to train models unless the customer opts in. | Abuse-monitoring logs may contain prompts and outputs and are generally retained for up to 30 days; some stateful endpoints persist data. | Zero Data Retention requires approval and changes feature eligibility; endpoint behaviour must be checked. |
| Anthropic API | Commercial inputs and outputs are not used for training by default. | API inputs and outputs are normally deleted within 30 days, with policy, legal, feedback, files, and flagged-content exceptions. | Zero-data-retention arrangements require agreement and do not cover every feature. |
| Microsoft Foundry | Customer prompts and completions are not used to train foundation models without permission. | Stateful features and abuse-monitoring processes can store or expose selected content under documented conditions. | Geography, deployment type, model, monitoring, and stateful features change the data path. |
| Google Cloud managed generative AI | Customer data is not used to train or fine-tune models without permission or instruction. | Some models, abuse monitoring, grounding, and advanced features can log prompts or responses for defined periods. | Achieving zero retention requires feature-by-feature configuration and may be impossible for some capabilities. |

## Interpretation

Provider choice alone does not settle privacy. The effective data path is a combination of provider, product tier, contract, region, model, endpoint, optional tools, logging, feedback, grounding, caching, files, and application-side telemetry.

## Confidence and Limitations

High confidence in the documented provider controls as retrieved. No provider contract, Singapore deployment, pricing plan, region, or data-processing addendum has been selected. Provider documentation is mutable and is not legal advice.

## Implication and Follow-Up

- Keep provider selection open during analysis.
- Require a design-time data-flow review and a feature-level retention matrix before real resume processing.
- Use synthetic resumes and synthetic job data for evaluation until the data decision is approved.
- Do not send a full resume when a smaller, user-approved excerpt or structured fact is sufficient.
