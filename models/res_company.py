from odoo import api, fields, models
from odoo.exceptions import UserError


class ResCompany(models.Model):
    _inherit = "res.company"

    currency_provider = fields.Selection(
        selection_add=[("fyscalys_dgi", "[CD] DGI (via Fyscalys)")],
        ondelete={"fyscalys_dgi": "set null"})

    @api.depends("country_id")
    def _compute_currency_provider(self):
        # Société en RDC liée à Fyscalys : la DGI est la source proposée.
        super()._compute_currency_provider()
        for company in self.filtered(lambda c: c.country_id.code == "CD" and c.fyscalys_company_id):
            company.currency_provider = "fyscalys_dgi"

    def _parse_fyscalys_dgi_data(self, available_currencies):
        """Source « DGI (via Fyscalys) » : {code: (taux, date)}, tous rapportés au franc congolais (taux 1)."""
        company = self.filtered("fyscalys_company_id")[:1]
        if not company:
            raise UserError(self.env._("La source « DGI (via Fyscalys) » demande une société liée à Fyscalys."))
        today = fields.Date.context_today(self)
        result = {"CDF": (1.0, today)}
        for code, (rate, date) in company._fyscalys_dgi_rates().items():
            result[code] = (1.0 / rate, date)
        return result
