# Fyscalys SFE — Taux de change DGI pour Odoo

Module de liaison entre [fyscalys-sfe](https://github.com/Masshen/fyscalys-sfe) et la
mise à jour automatique des taux d'Odoo (`currency_rate_live`, Enterprise) : les taux
publiés par la DGI deviennent une source au même titre que la BCE ou les autres
banques centrales.

**Installé automatiquement** avec `fyscalys_sfe` dès que `currency_rate_live` est
présent — pas d'installation séparée à faire en général. Publié dans son propre dépôt
uniquement pour que son code source reste indépendant et facile à auditer.

## Branches

| Branche | Odoo |
|---|---|
| `18.0` (par défaut) | Odoo 18 |
| `19.0` | Odoo 19 |

## Installation

```bash
git clone --branch 18.0 https://github.com/Masshen/fyscalys-sfe-currency.git fyscalys_sfe_currency
```

Déposez le dossier dans le même chemin d'extensions que
[fyscalys-sfe](https://github.com/Masshen/fyscalys-sfe) (prérequis) et que
`currency_rate_live` (Odoo Enterprise).

## Licence

[OPL-1](https://www.odoo.com/documentation/user/18.0/legal/licenses.html) (Odoo
Proprietary License v1.0) — voir [`LICENSE`](LICENSE).
