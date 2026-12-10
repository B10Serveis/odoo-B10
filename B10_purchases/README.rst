=====================
B10 Purchases
=====================

Mòdul de compres de Batista10:

* Plantilles d'email de compres.
* Dissenys d'impressió de pressupost de compra i comanda de compra.

Usage
=====

To use this module, you need to:

**Instal·lació de field_encryption:**

El mòdul **field_encryption** és requereix per emmagatzemar i desxifrar el camp de contrasenya de proveïdor.

1. Clona el repositori oficial:

   .. code-block:: bash

      cd /ruta/al/teu/addons
      git clone https://github.com/ShahAlamSumon/field_encryption.git

2. Afegeix `field_encryption` al teu `addons_path` del `odoo.conf`:

   .. code-block:: ini

      [options]
      addons_path = /ruta/al/teu/addons, /altres/camins, ...

3. Marca **field_encryption** com a mòdul global:

   .. code-block:: ini

      [options]
      server_wide_modules = web,web_kanban_gauge,field_encryption

4. Reinicia Odoo. Cada base de dades desa el paràmetre `field_encryption.key_path`, que apunta al fitxer global `conf/field_encryption.key`. El mòdul crea aquest fitxer automàticament; no el moguis ni el regeneris.

5. En una instal·lació existent, actualitza **field_encryption** en cada base de dades perquè la migració torni a xifrar les dades amb la clau nova sense perdre'n el contingut.

Un cop fet això, podràs instal·lar **B10 Purchases** amb la funcionalitat d’encriptació activada.

Changelog
=========

17.0.0.1.0 (2025-01-15)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Creat a V.17.
* [ADD] Documents de comanda i pressupost de compra.
* [ADD] Emails de comanda i pressupost de compra.

17.0.0.1.1 (2025-02-12)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Eliminar t-field-options dels documents.

17.0.1.2.1 (2025-02-27)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Afegir data d'arribada esperada a comanda de compra.

17.0.1.3.1 (2025-07-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Integració de la pestanya “Access” i checkbox per a proveïdors.

17.0.1.3.2 (2025-07-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] **Security**: afegits grups de permisos “Provider Password Reader” i “Provider Password Manager” per controlar qui pot visualitzar i modificar les contrasenyes.

17.0.1.3.3 (2025-10-03)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Camp de contrasenya editable o no en vista de proveïdor segons grups.

17.0.1.3.4 (2025-11-28)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Mostra la companyia del document en lloc de la de l'usuari en les plantilles de correu (per compatibilitat amb multiempresa). Les plantilles existents són reemplaçades en actualitzar.

Credits
=======

Authors
~~~~~~~

* Batista10

Contributors
~~~~~~~~~~~~

* Marc Tormo i Bochaca <marc@batista10.cat> (https://www.batista10.cat)
* Joan Llimiñana i Sabaté <joan@batista10.cat> (https://www.batista10.cat)
* Pol Comas i Romero <pol@batista10.cat> (https://www.batista10.cat)
* Ivan Vilata i Balaguer <ivan@batista10.cat> (https://www.batista10.cat)

Other credits
~~~~~~~~~~~~~

The development of this module has been financially supported by:

* Batista10

Maintainers
~~~~~~~~~~~

This module is maintained by Batista10.
