# Contributing

Thanks for helping make UAE property costs transparent.

## Good first contributions

- Fee/regulatory updates for Abu Dhabi, Sharjah, and other Emirates
  (with a source link in the pull request)
- Currency conversion helpers (INR, GBP, USD, EUR)
- Translations of the README (Malayalam, Hindi, Arabic, Urdu)
- Additional tests and edge cases
- A small web demo (static HTML/JS) using the same formulas

## Development

```bash
git clone https://github.com/Khalid-mahamood/uae-property-costs
cd uae-property-costs
pip install -e .
python -m unittest discover -s tests -v
```

Please keep the library dependency-free, add a test for every new
calculation, and cite a source for any fee or threshold you add or change.

## Reporting incorrect figures

Open an issue with the correct figure, its source, and the date it took
effect. Regulatory accuracy matters more than speed here.
