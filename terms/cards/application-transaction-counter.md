---
id: application-transaction-counter
term: Application Transaction Counter
term_fa: شمارنده تراکنش کارت
acronym: ATC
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

# Application Transaction Counter (ATC)

**Category:** Cards & Card Processing

## Definition (EN)

A fundamental architectural entity and specification in card scheme acquiring, tokenisation, and clearing protocols. Defines Application Transaction Counter (ATC) within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

counter داخلی chip برای کمک به کنترل replay و risk.

## Worldwide Production Case

Visa and Mastercard card networks enforce EMVCo specifications, network tokenisation, and dynamic 3-D Secure 2.2 risk challenges for cross-border acquiring.

## Iran / Regional Case

The Shetab network connects all domestic debit cards using ISO 8583 bitmaps, validating PIN blocks via bank HSMs without international card brand connectivity.
