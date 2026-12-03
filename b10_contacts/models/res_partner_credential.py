# Copyright (C) 2026 Batista10 (https://batista10.cat/).
# @author: Ivan Vilata i Balaguer <ivan@batista10.cat>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResPartnerCredential(models.Model):
    _name = "res.partner.credential"
    _description = "Partner-related information for accessing a service"

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        readonly=True,
        index=True,
        ondelete="cascade",
    )

    encrypted = fields.Encrypted(
        string="Encrypted",
        help="Technical field for encrypted fields storage, do not edit",
        readonly=True,
        invisible=True,
    )

    url = fields.Char(
        string="Service URL or location",
    )
    username = fields.Char(
        string="Login or identifier",
    )
    password = fields.Char(
        string="Password or secret token",
        encrypt="encrypted",
    )
    notes = fields.Char(
        string="Notes",
    )
