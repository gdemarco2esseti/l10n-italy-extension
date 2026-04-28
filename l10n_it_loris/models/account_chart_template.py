from odoo import models


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    def _get_chart_template_mapping(self, get_all=False):
        ir_module_module_model = self.env["ir.module.module"]
        field = ir_module_module_model._fields["account_templates"]
        modules = self.env.cache.get_records(
            ir_module_module_model, field
        ) or ir_module_module_model.sudo().search([])
        res = {}

        for mapping in modules.mapped("account_templates"):
            for name, template in mapping.items():
                if get_all or template["visible"]:
                    if name == "it_loris":
                        template["name"] = "Loris Srl"

                    res[name] = template

        return res
