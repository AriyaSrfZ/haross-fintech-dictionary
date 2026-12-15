---
id: payment-success-rate
term: Payment Success Rate
term_fa: نرخ موفقیت پرداخت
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

# Payment Success Rate

**Category:** Payments & Money Movement

## Definition (EN)

A fundamental architectural entity and specification in payment processing rails and transaction switching architecture. Defines Payment Success Rate within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

درصد پرداخت‌های موفق نسبت به کل تلاش‌های معتبر.

## Worldwide Production Case

Global payment gateways (Stripe, Adyen, Worldpay) process real-time authorizations via multi-region API switches with sub-100ms processing SLAs and automated retry logic.

## Iran / Regional Case

Iranian payment gateways operate under Shaparak regulations, routing IPG transactions through accredited PSP switches with mandatory dynamic Harim OTP.
