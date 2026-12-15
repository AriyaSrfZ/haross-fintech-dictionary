---
id: direct-debit
term: Direct Debit
term_fa: برداشت مستقیم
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

# Direct Debit

**Category:** Payments & Money Movement

## Definition (EN)

A recurring or one-off pre-authorized pull transaction initiated by a merchant or biller from the debtor's account.

## Definition (FA)

برداشت از حساب پرداخت‌کننده توسط طلبکار بر اساس mandate یا مجوز قبلی.

## Worldwide Production Case

Global payment gateways (Stripe, Adyen, Worldpay) process real-time authorizations via multi-region API switches with sub-100ms processing SLAs and automated retry logic.

## Iran / Regional Case

Iranian payment gateways operate under Shaparak regulations, routing IPG transactions through accredited PSP switches with mandatory dynamic Harim OTP.
