---
id: clearing-account
term: Clearing Account
term_fa: حساب کلیرینگ
acronym: ''
category: ledger
category_en: Ledger & Core Banking
roles:
- Engineering
- Finance
- Operations
sources:
- bis-cpmi
---

# Clearing Account

**Category:** Ledger & Core Banking

## Definition (EN)

A fundamental architectural entity and specification in immutable double-entry accounting ledgers, concurrency locks, and balance invariant verification. Defines Clearing Account within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

حساب موقت برای نگهداری مبالغ در مسیر reconciliation یا settlement.

## Worldwide Production Case

High-throughput financial ledgers (TigerBeetle, Modern Treasury) enforce strict double-entry invariants, immutable append-only storage, and zero data loss across nodes.

## Iran / Regional Case

High-throughput Iranian financial platforms implement double-entry ledgers in PostgreSQL and ScyllaDB, enforcing balance reservations with Redis locks.
