---
id: idempotency
term: Idempotency
term_fa: ایدِمپوتنسی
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

# Idempotency

**Category:** Fintech Engineering & Platform

## Definition (EN)

The architectural property ensuring that repeating the exact same API request or transaction message produces identical system state with zero duplicate debit or credit side-effects.

## Definition (FA)

ویژگی عملیاتی که تکرار یک درخواست یکسان اثر مالی اضافه ایجاد نکند.

## Worldwide Production Case

Stripe requires the Idempotency-Key HTTP header on all mutating POST requests, caching the initial response in Redis for 24 hours to prevent duplicate account debits.

## Iran / Regional Case

Iranian payment switches enforce transaction idempotency using terminal TID, STAN (Field 11), and RRN (Field 37) lookups in distributed Redis clusters to block duplicate debits.
