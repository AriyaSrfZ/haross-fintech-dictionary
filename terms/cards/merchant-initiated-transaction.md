---
id: merchant-initiated-transaction
term: Merchant-Initiated Transaction
term_fa: تراکنش آغازشده توسط پذیرنده
acronym: MIT
category: cards
category_en: Cards & Card Processing
roles:
- Product
- Engineering
- Risk
sources:
- visa-dev
- emvco
- pci
---

# Merchant-Initiated Transaction (MIT)

**Category:** Cards & Card Processing

## Definition (EN)

A fundamental architectural entity and specification in card scheme acquiring, tokenisation, and clearing protocols. Defines Merchant-Initiated Transaction (MIT) within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

پرداختی که merchant بر اساس credential و مجوز قبلی، بدون حضور فعال cardholder آغاز می‌کند.

## Worldwide Production Case

Visa and Mastercard card networks enforce EMVCo specifications, network tokenisation, and dynamic 3-D Secure 2.2 risk challenges for cross-border acquiring.

## Iran / Regional Case

The Shetab network connects all domestic debit cards using ISO 8583 bitmaps, validating PIN blocks via bank HSMs without international card brand connectivity.
