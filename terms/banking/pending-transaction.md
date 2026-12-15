---
id: pending-transaction
term: Pending Transaction
term_fa: تراکنش در انتظار
acronym: ''
category: banking
category_en: Banking & Accounts
roles:
- Product
- Business
- Operations
sources:
- ecb
- bis-cpmi
---

# Pending Transaction

**Category:** Banking & Accounts

## Definition (EN)

A fundamental architectural entity and specification in core banking ledgers, account topologies, and balance state machines. Defines Pending Transaction within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

تراکنشی که ایجاد شده اما هنوز final یا posted نشده است.

## Worldwide Production Case

Tier-1 core banking engines (Thought Machine, Mambu, Temenos) utilize event-driven ledgers to record real-time balance movements and interest calculations.

## Iran / Regional Case

Iranian commercial banks issue 26-character ISO 13616 SHEBA identifiers, routing batch and real-time interbank funds across Paya and Satna clearing channels.
