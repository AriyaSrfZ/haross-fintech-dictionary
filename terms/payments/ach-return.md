---
id: ach-return
term: ACH Return
term_fa: برگشت ACH
acronym: ''
category: payments
category_en: Payments & Money Movement
roles:
- Product
- Engineering
- Operations
sources:
- bis-cpmi
- ecb
- fed
---

# ACH Return

**Category:** Payments & Money Movement

## Definition (EN)

A fundamental architectural entity and specification in payment processing rails and transaction switching architecture. Defines ACH Return within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

بازگرداندن entry توسط RDFI با reason code مشخص.

## Worldwide Production Case

Global payment gateways (Stripe, Adyen, Worldpay) process real-time authorizations via multi-region API switches with sub-100ms processing SLAs and automated retry logic.

## Iran / Regional Case

Iranian payment gateways operate under Shaparak regulations, routing IPG transactions through accredited PSP switches with mandatory dynamic Harim OTP.
