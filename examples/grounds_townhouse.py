"""Worked example: AED 2.65M townhouse, 5% down, 60/40 plan."""

from uae_property_costs import cash_to_secure, payment_schedule

price = 2_650_000
result = cash_to_secure(price)
print(f"Down payment:   AED {result.down_payment_aed:,.0f}")
print(f"DLD fee (4%):   AED {result.dld_fee_aed:,.0f}")
print(f"Cash to secure: AED {result.total_aed:,.0f}\n")

for item in payment_schedule(
    price, [("Booking", 5), ("Construction", 55), ("Handover", 40)]
):
    print(f"{item.label:<14} {item.percent:>4.0f}%  AED {item.amount_aed:,.0f}")
