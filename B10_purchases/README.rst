===================
Batista10 - Compres
===================

Mòdul de compres de Batista10:

* Plantilles d'email de compres.
* Dissenys d'impressió de pressupost de compra i comanda de compra.

Forma d’ús
==========

Instal·lació de field_encryption
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El mòdul **field_encryption** és requereix per emmagatzemar i desxifrar el camp de contrasenya de proveïdor.

1. Clona el repositori oficial:

   .. code-block:: bash

      cd /ruta/al/teu/addons
      git clone https://github.com/ShahAlamSumon/field_encryption.git

2. Afegeix ``field_encryption`` al teu ``addons_path`` del ``odoo.conf``:

   .. code-block:: ini

      [options]
      addons_path = /ruta/al/teu/addons, /altres/camins, ...

3. Marca **field_encryption** com a mòdul global:

   .. code-block:: ini

      [options]
      server_wide_modules = web,web_kanban_gauge,field_encryption

4. Genera una clau d’encriptació segura de 32 bytes en Base64. Per exemple:

   .. code-block:: python

      from cryptography.fernet import Fernet
      Fernet.generate_key().decode()

5. Afig la clau generada al ``odoo.conf``:

   .. code-block:: ini

      [options]
      encryption_key = <la-teva-clau-base64-de-32-bytes>

6. Reinicia Odoo i comprova que el mòdul **field_encryption** aparegui a la llista d’Apps.

Un cop fet això, podràs instal·lar **Batista10 - Compres** amb la funcionalitat d’encriptació activada.

Historial de canvis
===================

16.0.0.1.0 (2025-01-03)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Creat a V.16.
* [ADD] Documents de comanda i pressupost de compra.
* [ADD] Emails de comanda i pressupost de compra.

16.0.1.2.0 (2025-01-03)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Afegir data d'arribada esperada a comanda de compra.

16.0.1.3.1 (2025-07-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] Integració de la pestanya “Access” i checkbox per a proveïdors.

16.0.1.3.2 (2025-07-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [ADD] **Seguretat**: afegits grups de permisos “Provider Password Reader” i “Provider Password Manager” per controlar qui pot visualitzar i modificar les contrasenyes.

16.0.1.3.3 (2025-08-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Substituida la classe deprecated ``table-condensed`` per ``table-sm`` de Bootstrap 4 en plantilla ``views/B10_purchase_quotation_report.xml``.

16.0.1.3.4 (2025-10-22)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Correcció d'error en camp de company primary color.

16.0.1.3.5 (2025-11-28)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Mostra la companyia del document en lloc de la de l'usuari en les plantilles de correu (per compatibilitat amb multiempresa). Les plantilles existents són reemplaçades en actualitzar.

16.0.1.3.6 (2026-04-07)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Evita avisos diversos relacionats amb el format de les plantilles de comanda i pressupost de compra.

16.0.2.0.0 (2026-12-10)
~~~~~~~~~~~~~~~~~~~~~~~

* [REF] Elimina la funcionalitat d’accessos de proveïdor, reemplaçant‐la per la de credencials de contacte oferida pel mòdul Contactes de Batista10. Si existeixen proveïdors amb accessos existents, són migrats a credencials de contacte en actualitzar el mòdul.

Crèdits
=======

Autors
~~~~~~

* Batista10 (https://batista10.cat/)

Contribuïdors
~~~~~~~~~~~~~

* Marc Tormo i Bochaca <marc@batista10.cat> (https://www.batista10.cat)
* Joan Llimiñana i Sabaté <joan@batista10.cat> (https://www.batista10.cat)
* Pol Comas i Romero <pol@batista10.cat> (https://www.batista10.cat)
* Ivan Vilata i Balaguer <ivan@batista10.cat> (https://www.batista10.cat)

Altres crèdits
~~~~~~~~~~~~~~

El desenvolupament d’aquest mòdul ha estat finançat per:

* Batista10 (https://batista10.cat/)

Mantenidors
~~~~~~~~~~~

Aquest mòdul està mantingut per Batista10 (https://batista10.cat/).
