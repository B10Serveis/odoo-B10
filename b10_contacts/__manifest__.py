# Copyright (C) 2025, 2026 Batista10 (https://batista10.cat/).
# @author: Pol Comas i Romero <pol@batista10.cat>
# @author: Joan Llimiñana i Sabaté <joan@batista10.cat>
# @author: Ivan Vilata i Balaguer <ivan@batista10.cat>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Batista10 - Contacts",
    "summary": "Personalitzacions de contactes B10",
    "version": "18.0.1.2.0",
    "development_status": "Production/Stable",
    "category": "Customizations",
    "author": "Batista10",
    "website": "https://batista10.cat/",
    "license": "AGPL-3",
    "depends": ["base", "contacts", "field_encryption"],
    "data": [
        "security/groups.xml",
        "security/ir.model.access.csv",
        "data/res.country.state.csv",
        "views/res_partner_view.xml",
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
}
