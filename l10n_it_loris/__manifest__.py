{
    "name": "Loris - Accounting",
    "countries": ["it"],
    "description": """
Piano dei conti italiano di Loris.
================================================

Italian accounting chart and localization for Loris Srl.
    """,
    "author": "EsseTech",
    "website": "https://essetech.it/",
    "category": "Accounting/Localizations/Account Charts",
    "version": "18.0.1.0.0",
    "license": "LGPL-3",
    "auto_install": ["account"],
    "depends": [
        "l10n_it",
        "account",
        "base_iban",
        "base_vat",
    ],
    "data": [
        "data/account_account_tag.xml",
        "data/account_tax_tags_custom.xml",
        "reports/report_invoice.xml",
    ],
}
