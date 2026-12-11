{
    "name": "Fyscalys SFE – Taux de change de la DGI",
    "version": "18.0.1.0.1",
    "summary": "Ajoute « DGI (via Fyscalys) » aux sources de taux de change automatiques d'Odoo",
    "description": """
Liaison entre Fyscalys SFE et la mise à jour automatique des taux d'Odoo (currency_rate_live) :
les taux publiés par la DGI deviennent une source au même titre que la BCE ou les autres banques centrales.
""",
    "category": "Accounting/Localizations/EDI",
    "author": "Fyscalys",
    "website": "https://github.com/Masshen/fyscalys-sfe-currency",
    "license": "OPL-1",
    "development_status": "Production/Stable",
    "depends": ["fyscalys_sfe", "currency_rate_live"],
    "auto_install": True,
    "images": ["static/description/icon.png"],
    "installable": True,
}
