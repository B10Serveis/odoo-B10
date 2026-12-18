# Copyright (C) 2026 Batista10 (https://batista10.cat/).
# @author: Ivan Vilata i Balaguer <ivan@batista10.cat>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tools import parse_version


_MIG_ACC_TABLE = "b10_tmp_access2creds"


def migrate(cr, version):
    assert version  # script runs on upgrade

    cr.execute(
        "SELECT id FROM ir_model_fields"
        " WHERE name = 'x_provider_pwd' AND model = 'res.partner'"
    )
    if not cr.fetchone():
        return  # very old module version, no passwords

    cr.execute("""
        SELECT state, latest_version FROM ir_module_module
        WHERE name = 'b10_contacts'
    """)
    submod = cr.fetchone()
    assert(submod)  # dependency
    submod_state, submod_latest_version = submod
    assert(submod_state in ['installed', 'to install'])  # dependency
    if parse_version(submod_latest_version)[2:] < parse_version('1.3'):
        raise RuntimeError("Module b10_contacts >= 1.3.0 is required for using"
                           " this version of this module.")

    cr.execute(f"DROP TABLE IF EXISTS {_MIG_ACC_TABLE}")
    cr.execute(
        f"CREATE TABLE {_MIG_ACC_TABLE} AS"
        " SELECT id, x_provider_url, x_provider_user, x_provider_pwd_encrypted"
        " FROM res_partner WHERE x_is_provider_access"
    )
