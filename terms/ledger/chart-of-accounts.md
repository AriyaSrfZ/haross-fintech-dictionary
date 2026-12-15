---
id: chart-of-accounts
term: Chart of Accounts
term_fa: کدینگ حساب‌ها
acronym: CoA
category: ledger
category_en: Ledger & Core Banking
roles:
- Engineering
- Finance
- Operations
sources:
- bis-cpmi
---

# Chart of Accounts (CoA)

**Category:** Ledger & Core Banking

## Definition (EN)

A fundamental architectural entity and specification in immutable double-entry accounting ledgers, concurrency locks, and balance invariant verification. Defines Chart of Accounts (CoA) within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

ساختار طبقه‌بندی حساب‌های GL.

## Worldwide Production Case

High-throughput financial ledgers (TigerBeetle, Modern Treasury) enforce strict double-entry invariants, immutable append-only storage, and zero data loss across nodes.

## Iran / Regional Case

High-throughput Iranian financial platforms implement double-entry ledgers in PostgreSQL and ScyllaDB, enforcing balance reservations with Redis locks.
