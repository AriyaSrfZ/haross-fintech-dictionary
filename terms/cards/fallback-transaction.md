---
id: fallback-transaction
term: Fallback Transaction
term_fa: تراکنش fallback
acronym: ''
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

# Fallback Transaction

**Category:** Cards & Card Processing

## Definition (EN)

A fundamental architectural entity and specification in card scheme acquiring, tokenisation, and clearing protocols. Defines Fallback Transaction within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

استفاده از روش جایگزین مثل magstripe وقتی chip قابل خواندن نیست.

## Worldwide Production Case

Visa and Mastercard card networks enforce EMVCo specifications, network tokenisation, and dynamic 3-D Secure 2.2 risk challenges for cross-border acquiring.

## Iran / Regional Case

The Shetab network connects all domestic debit cards using ISO 8583 bitmaps, validating PIN blocks via bank HSMs without international card brand connectivity.
