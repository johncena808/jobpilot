---
status: active
owner: governance-owner
last-reviewed: 2026-07-21
authority: decision
links: []
---

# Source Policy

Each source proposed for use must have a record in the applicable design contract that states its permitted access, attribution, retained fields, canonical identity, freshness expectations, rate limits, error/degradation behaviour, and launch classification.

Adapter implementation, status, fixtures, benchmarks, and tests remain canonical under `job-portals/<source>/`. This file defines the cross-product policy only; it must not duplicate adapter inventories or generated reports.

Launch classifications are use-specific:

- **approved_launch** - approved for the stated launch use after permission, attribution, freshness, identity, retention, rate-limit, quality, and degradation review;
- **research_only** - useful for evidence or direct human research, not live product ingestion;
- **partner_gated** - legitimate path requires partnership, onboarding, contract, or commercial approval;
- **market_analysis_only** - aggregate or analytical context, not individual live-job discovery;
- **scraper_prohibited** - scraping or scraping-like automation is not permitted for the assessed path;
- **experimental** - controlled evaluation only, with no launch approval;
- **unavailable** - cannot be used under current access, policy, cost, or technical constraints;
- **retired** - previously considered but no longer current or suitable.

Classification must name the intended use. Public browsing, a working adapter, a free tier, or an API key does not by itself create `approved_launch` status.
