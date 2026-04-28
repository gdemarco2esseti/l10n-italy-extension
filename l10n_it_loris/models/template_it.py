from odoo import models
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("it_loris")
    def _get_it_loris_template_data(self):
        return {
            "property_account_receivable_id": "loris_1_1_P_30_G",
            "property_account_payable_id": "loris_1_1_P_37_G",
            "property_account_expense_categ_id": "loris_4_4_E_30_G",
            "property_account_income_categ_id": "loris_5_5_E_01_G",
        }

    @template("it_loris", "res.company")
    def _get_it_loris_res_company(self):
        return {
            self.env.company.id: {
                "cash_account_code_prefix": "180",
                "bank_account_code_prefix": "182",
                "transfer_account_code_prefix": "183",
                "currency_id": "base.EUR",
                "account_fiscal_country_id": "base.it",
                "income_currency_exchange_account_id": "loris_5_5_E_33_G",
                "expense_currency_exchange_account_id": "loris_4_4_E_116_G",
                "account_default_pos_receivable_account_id": "loris_1_1_P_30_G",
                "account_purchase_tax_id": "tax_iva_22_a_purchase_136",
                "account_sale_tax_id": "tax_iva_22_v_sale_137",
                "account_journal_early_pay_discount_loss_account_id": "loris_4_4_E_15_G",
                "account_journal_early_pay_discount_gain_account_id": "loris_5_5_E_13_G",
                "tax_calculation_rounding_method": "round_globally",
            }
        }
