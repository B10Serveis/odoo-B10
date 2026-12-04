# Copyright (C) 2026 Batista10 (https://batista10.cat/).
# @author: Ivan Vilata i Balaguer <ivan@batista10.cat>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    credential_ids = fields.One2many(
        "res.partner.credential",
        "partner_id",
        string="Credentials",
        groups="b10_contacts.group_credentials_reader",
    )
