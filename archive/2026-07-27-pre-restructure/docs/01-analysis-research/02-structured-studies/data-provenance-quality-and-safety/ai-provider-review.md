---
id: STUDY-AI-001
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../01-public-evidence/ai-and-job-seeking/EVID-20260721-ai-provider-data-controls.md
  - ../../04-synthesis-and-decision-inputs/dec-005-ai-boundary.md
---

# AI Provider Review

## Purpose

Compare provider-level constraints that matter before JobPilot sends candidate or job data to a model. This is not a procurement decision and does not approve any provider.

## Review Matrix

| Review dimension | OpenAI API | Anthropic API | Microsoft Foundry | Google Cloud managed GenAI | JobPilot decision rule |
|---|---|---|---|---|---|
| Commercial data used for foundation-model training by default | No, according to official API documentation. | No, according to commercial-product privacy guidance. | No without permission or instruction. | No without permission or instruction. | Contract and active configuration must confirm this. |
| Standard retention signal | Abuse-monitoring logs up to 30 days; application state varies by endpoint. | API inputs/outputs normally deleted within 30 days; exceptions apply. | Monitoring and stateful-feature retention vary. | Monitoring, grounding, and model-specific retention vary. | Record effective retention by feature, not provider name. |
| Zero-retention path | Approval- and endpoint-dependent. | Agreement- and feature-dependent. | Modified monitoring and deployment controls vary. | Requires configuration; some features cannot achieve it. | Zero retention is a verified configuration state, never an assumption. |
| Regional processing | Region and feature dependent. | Contract/service dependent. | Geography and deployment type dependent. | Region and feature dependent. | Map transfer path against PDPA transfer obligations. |
| Stateful tools, files, caching, or web grounding | Can change application-state retention and third-party exposure. | Files, caching, tools, feedback, and flagged use can change retention. | Assistants, responses, batch, connected data, and monitoring change the path. | Grounding and advanced features can add logging. | Start stateless and tool-free; add features only after review. |
| Evaluation requirement | Model/version-specific synthetic evaluation required. | Model/version-specific synthetic evaluation required. | Deployment/model-specific synthetic evaluation required. | Model/version-specific synthetic evaluation required. | No provider is approved on policy statements alone. |

## Minimum Procurement Evidence

Before any real resume or application content is sent externally, capture:

1. legal entity, service, plan, contract, and data-processing terms;
2. model and endpoint names, region, subprocessors, and transfer path;
3. default and configured prompt, output, file, cache, feedback, safety, and telemetry retention;
4. training opt-in/opt-out status and administrator controls;
5. deletion, access, audit, incident, and service-degradation behaviour;
6. price, rate limits, model lifecycle, and migration plan;
7. synthetic evaluation results for factuality, omission, fabricated qualifications, bias, prompt injection, and user review effort.

## Research Verdict

All four are `experimental` provider candidates for synthetic evaluation only. None is `approved_launch` for personal resume processing during analysis. A non-AI comparison flow remains the required fallback.
