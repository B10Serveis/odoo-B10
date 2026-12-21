from odoo import api, models


class AccountPaymentMethod(models.Model):
    _inherit = "account.payment.method"

    @api.model
    def _get_payment_method_information(self):
        information = super()._get_payment_method_information()
        information["bank_transfer"] = {
            "mode": "multi",
            "domain": [("type", "=", "bank")],
        }
        return information
