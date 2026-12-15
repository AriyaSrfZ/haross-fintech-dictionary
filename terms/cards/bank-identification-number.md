---
id: bank-identification-number
term: Bank Identification Number
term_fa: شماره شناسایی بانک
acronym: BIN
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

# Bank Identification Number (BIN)

**Category:** Cards & Card Processing

## Definition (EN)

A fundamental architectural entity and specification in card scheme acquiring, tokenisation, and clearing protocols. Defines Bank Identification Number (BIN) within production workflows, ensuring deterministic state transitions, regulatory adherence, and operational reliability across distributed nodes.

## Definition (FA)

پیش‌شماره کارت برای شناسایی issuer و ویژگی‌های کارت؛ امروزه معمولاً ۶ یا ۸ رقم.

## Worldwide Production Case

Visa and Mastercard card networks enforce EMVCo specifications, network tokenisation, and dynamic 3-D Secure 2.2 risk challenges for cross-border acquiring.

## Iran / Regional Case

The Shetab network connects all domestic debit cards using ISO 8583 bitmaps, validating PIN blocks via bank HSMs without international card brand connectivity.
