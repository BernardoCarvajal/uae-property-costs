"""Command-line interface: ``uae-property-costs 2650000``."""

from __future__ import annotations

import argparse

from .calculator import cash_to_secure, golden_visa_eligible, payment_schedule


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="uae-property-costs",
        description="Real upfront cash and payment schedule for a UAE property.",
    )
    parser.add_argument("price", type=float, help="Property price in AED")
    parser.add_argument("--down", type=float, default=5, help="Down payment %% (default 5)")
    parser.add_argument("--dld", type=float, default=4, help="DLD fee %% (default 4)")
    parser.add_argument(
        "--plan",
        default="Booking:5,Construction:55,Handover:40",
        help="Comma-separated Label:Percent pairs summing to 100",
    )
    args = parser.parse_args(argv)

    result = cash_to_secure(args.price, args.down / 100, args.dld / 100)
    print(f"Price:              AED {result.price_aed:,.0f}")
    print(f"Down payment:       AED {result.down_payment_aed:,.0f}")
    print(f"DLD fee:            AED {result.dld_fee_aed:,.0f}")
    print(f"Cash to secure:     AED {result.total_aed:,.0f}")
    print(
        "Golden Visa value threshold met: "
        + ("yes (eligibility only, not a guarantee)"
           if golden_visa_eligible(args.price) else "no")
    )
    plan = []
    for part in args.plan.split(","):
        label, _, percent = part.partition(":")
        plan.append((label.strip(), float(percent)))
    print("\nPayment schedule:")
    for item in payment_schedule(args.price, plan):
        print(f"  {item.label:<16} {item.percent:>5.1f}%  AED {item.amount_aed:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
