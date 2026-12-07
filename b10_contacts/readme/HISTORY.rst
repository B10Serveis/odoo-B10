18.0.1.0.0 (2025-08-05)
~~~~~~~~~~~~~~~~~~~~~~~
* [ADD] Migrat State Original Name de 17.0.
* [ADD] Nou mòdul **b10_contacts**.  
* [ADD] Camp `original_name` a `res.country.state`.  
* [ADD] Carrega noms originals de les províncies espanyoles via CSV.

18.0.1.1.0 (2025-08-07)
~~~~~~~~~~~~~~~~~~~~~~~
* [ADD] Override de `create()` a `res.country.state` per permetre només als administradors (grup Settings) crear estats/provincias.

18.0.1.2.0 (2026-04-23)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Elimina la dependència de ``b10_settings_hub``.

19.0.1.0.0 (2026-11-23)
~~~~~~~~~~~~~~~~~~~~~~~

* [MIG] Migrat a Odoo 19 i adaptat ``create()`` per a la creació per lots.

19.0.1.3.0 (2026-12-29)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Permet múltiples credencials relacionades amb un contacte.
