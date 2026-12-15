---
id: service-level-indicator
term: Service Level Indicator
term_fa: شاخص سطح خدمت
acronym: SLI
category: engineering
category_en: Fintech Engineering & Platform
roles:
- Engineering
- SRE
- Architecture
sources:
- openid
- iso20022
---

# Service Level Indicator (SLI)

**Category:** Fintech Engineering & Platform

## Definition (EN)

A fundamental architectural entity and specification in high-availability distributed systems, idempotency patterns, and fault-tolerant architecture. Defines Service Level Indicator (SLI) within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

متریک واقعی برای سنجش reliability مثل success rate یا latency.

## Worldwide Production Case

Distributed systems architectures utilize Redis distributed locks, gRPC streaming, and ScyllaDB append-only logs to deliver five-nines service uptime.

## Iran / Regional Case

Fintech engineering teams in Iran deploy multi-zone active-active clusters between Tehran data centers, utilizing circuit breakers to survive PSP gateway outages.
