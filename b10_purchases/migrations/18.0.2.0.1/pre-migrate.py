# Copyright (C) 2026 Batista10 (https://batista10.cat/).
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, SUPERUSER_ID


def migrate(cr, version):
    """Remove the legacy partner view after provider fields moved to credentials."""
    if not version:
        return

    env = api.Environment(cr, SUPERUSER_ID, {})
    view_data = env["ir.model.data"].search(
        [
            ("module", "in", ["b10_purchases", "B10_purchases"]),
            ("name", "=", "view_partner_form_b10_purchases"),
            ("model", "=", "ir.ui.view"),
        ]
    )
    if not view_data:
        return

    views = env["ir.ui.view"].browse(view_data.mapped("res_id")).exists()
    views.unlink()
    view_data.exists().unlink()
