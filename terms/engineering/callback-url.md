---
id: callback-url
term: Callback URL
term_fa: آدرس callback
acronym: ''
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

# Callback URL

**Category:** Fintech Engineering & Platform

## Definition (EN)

A fundamental architectural entity and specification in high-availability distributed systems, idempotency patterns, and fault-tolerant architecture. Defines Callback URL within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

endpointی که provider نتیجه asynchronous را به آن ارسال می‌کند.

## Worldwide Production Case

Distributed systems architectures utilize Redis distributed locks, gRPC streaming, and ScyllaDB append-only logs to deliver five-nines service uptime.

## Iran / Regional Case

Fintech engineering teams in Iran deploy multi-zone active-active clusters between Tehran data centers, utilizing circuit breakers to survive PSP gateway outages.
