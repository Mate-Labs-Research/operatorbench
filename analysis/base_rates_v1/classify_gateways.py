"""Classify every gateway name seen in q01_gateway_inventory.csv (1-30 Oct 2026, 538 stores: the held-out stores are left out).

Classes
  manual            Shopify's own hand-entered payment ("manual", incl. app variants "manual (...)")
  offline_generic   generic hand-recorded tenders: cash, COD, bank deposit, money order, cheque, wire, ACH, invoice/terms,
                    external card terminals and other POS custom payment types
  custom_other      any other merchant-named payment method (not a processor, tender, marketplace or test gateway)
  processor         card / wallet / BNPL / HSA processors
  internal_tender   gift cards, store credit, Shop Cash, exchange or returns credit, loyalty credit
  marketplace       marketplace and integration gateways set by sales-channel apps (TikTok Shop, Amazon, Walmart, ...),
                    including blank gateway names on app orders
  test              Shopify's test gateway ("bogus")
"Typed" = manual + offline_generic + custom_other.
"""
import re, sys
import pandas as pd

inv = pd.read_csv('q01_gateway_inventory.csv', keep_default_na=False)

RULES = [
    ('test', r'^bogus$'),
    ('manual', r'^manual\b'),
    ('internal_tender', r'gift.?card|store.?credit|shop_cash|exchange.?credit|exchange-left|returns_credit|narvar|recharge_credits|pipo allowance|postco'),
    ('marketplace', r'tiktok|tts pay|amazon|walmart|ebay|targetplus|shein|faire|^marketplace$|convictional|^rokt$|purple dot|klickly|^zest$|airgoods|markettime|partner_shops|send_to_many|wholster|crowdship|doordash|guidefitter|legacy_oms_charge|^custom$|^external$|^$|^[a-z0-9]+-[a-z0-9]{7}$|^credit/debit card$|^venmo$|^paypal paylater$|^klarna pay over time$|^ccard$|^credit card installment$|^prepaid$|fragrance free nation'),
    ('processor', r'shopify_?payments|^shop pay$|paypal|braintree|stripe|authorize|adyen|klarna|afterpay|clearpay|affirm|sezzle|^zip|truemed|sika|fsa/hsa|flex|cash app pay|payoneer|airwallex|oceanpayment|global-e|cybersource|spreedly|bread pay|synchrony|progressive leasing|croissant pay|resolve pay|snap checkout|bitpay|solana pay|alipay|antom|revolut pay|bizum|local payment methods|alphapay|^fps$|googlepay|applepay|flow_commerce'),
    ('offline_generic', r'^cash$|cash on delivery|^cod$|bank deposit|money order|cheque|^check$|wire|bank transfer|^ach\b|invoice|credit terms|net ?\d+|zelle|external (terminal|payment|credit)|^square$|sensepass|cash in store|no charge|bank deposit'),
]

def classify(gw: str, n_app: int, n_paid: int) -> str:
    g = gw.strip().lower()
    # Capitalised "PayPal", "Venmo", "ApplePay" etc. are payment-method names passed through by marketplace apps:
    # every paid use is on an app order. Lower-case "paypal" is Shopify's own PayPal processor.
    if gw in ('PayPal', 'Venmo', 'ApplePay', 'Google Pay', 'Credit/debit card', 'PayPal PayLater', 'Klarna Pay over time', 'Klarna', 'Stripe', 'Apple Pay', 'GooglePay', 'Tiktok'):
        if n_paid and n_app == n_paid:
            return 'marketplace'
    for cls, rx in RULES:
        if re.search(rx, g):
            return cls
    return 'custom_other'

agg = inv.groupby('gateway', as_index=False).agg(stores=('stores', 'max'), paid_txns=('paid_txns', 'sum'),
                                                 paid_app_other=('paid_app_other', 'sum'), paid_pos=('paid_pos', 'sum'),
                                                 paid_draft=('paid_draft', 'sum'), paid_web=('paid_web', 'sum'))
agg['cls'] = [classify(g, a, p) for g, a, p in zip(agg.gateway, agg.paid_app_other, agg.paid_txns)]
agg = agg.sort_values(['cls', 'paid_txns'], ascending=[True, False])
agg.to_csv('gateway_classes.csv', index=False)
pd.set_option('display.width', 250)
for c, g in agg.groupby('cls'):
    print(f'\n== {c}: {len(g)} names, {g.paid_txns.sum()} paid txns')
    print(g[['gateway', 'stores', 'paid_txns', 'paid_web', 'paid_draft', 'paid_pos', 'paid_app_other']].head(60).to_string(index=False))
