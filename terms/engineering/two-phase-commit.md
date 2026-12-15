---
id: two-phase-commit
term: Two-Phase Commit
term_fa: تعهد دومرحله‌ای
acronym: 2PC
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

# Two-Phase Commit (2PC)

**Category:** Fintech Engineering & Platform

## Definition (EN)

A distributed consensus algorithm ensuring atomic transaction execution across disparate database nodes through synchronous prepare and commit phases.

## Definition (FA)

پروتکل هماهنگی commit بین چند resource manager.

## Worldwide Production Case

CockroachDB and AWS DynamoDB use two-phase commit consensus protocols to guarantee atomic multi-partition state machine transitions during distributed fund transfers.

## Iran / Regional Case

Fintech engineering teams in Iran deploy multi-zone active-active clusters between Tehran data centers, utilizing circuit breakers to survive PSP gateway outages.
