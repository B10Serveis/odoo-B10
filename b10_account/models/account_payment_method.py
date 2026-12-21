from odoo import models


class AccountPaymentMethod(models.Model):
    _inherit = "account.payment.method"

    def _get_payment_method_information(self):
        information = super()._get_payment_method_information()
        information["bank_transfer"] = {
            "mode": "multi",
            "type": ("bank",),
        }
        return information
