# Copyright (C) 2026 Batista10 (https://batista10.cat/).
# @author: Ivan Vilata i Balaguer <ivan@batista10.cat>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, SUPERUSER_ID


_MIG_ACC_TABLE = "b10_tmp_access2creds"


def _decrypt_password(encrypted, env_):
    class fake_record:
        env = env_
    json = fields.Encrypted.convert_to_record(None, encrypted, fake_record)
    return json['x_provider_pwd']


def migrate(cr, version):
    assert version  # script runs on upgrade

    try:
        cr.execute(
            "SELECT id, x_provider_url, x_provider_user, x_provider_pwd_encrypted"
            f" FROM {_MIG_ACC_TABLE}"
        )
    except Exception:
        return  # no migration table (or invalid)
    access_data = cr.fetchall()

    env = api.Environment(cr, SUPERUSER_ID, {})
    credential_data = [
        {"partner_id": partner_id,
         "url": url, "username": username,
         "password": _decrypt_password(encrypted, env) if encrypted else False}
        for (partner_id, url, username, encrypted) in access_data
    ]
    credentials_model = env["res.partner.credential"]
    credentials_model.create(credential_data)

    cr.execute(f"DROP TABLE {_MIG_ACC_TABLE}")
