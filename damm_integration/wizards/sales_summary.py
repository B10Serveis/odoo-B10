# Copyright 2026 Batista10
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import base64
import io

import xlsxwriter

from odoo import _, exceptions, fields, models


class DammSalesSummaryWizard(models.TransientModel):
    _name = "damm.sales.summary.wizard"
    _description = "Damm monthly sales and discounts report"

    date_start = fields.Date(required=True, default=fields.Date.today)
    date_end = fields.Date(required=True, default=fields.Date.today)
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company
    )
    line_ids = fields.One2many("damm.sales.summary.line", "wizard_id")
    excel_name = fields.Char()
    excel_data = fields.Binary()

    def action_view_report(self):
        self.ensure_one()
        if self.date_start > self.date_end:
            raise exceptions.ValidationError(
                _("The end date must be on or after the start date.")
            )
        damm_partner = self.company_id.damm_partner_id
        if not damm_partner:
            raise exceptions.UserError(
                _("Please configure which partner is the Damm company.")
            )

        self.line_ids.unlink()
        moves = self.env["account.move"].search(
            [
                ("company_id", "=", self.company_id.id),
                ("move_type", "in", ["out_invoice", "out_refund"]),
                ("state", "=", "posted"),
                ("invoice_date", ">=", self.date_start),
                ("invoice_date", "<=", self.date_end),
            ],
            order="invoice_date, name",
        )
        seller_partner_ids = set(damm_partner.ids)
        line_values = []
        for move in moves:
            for line in move.invoice_line_ids.filtered(
                lambda item: item.display_type == "product" and item.product_id
            ):
                if not seller_partner_ids.intersection(
                    line.product_id.seller_ids.partner_id.ids
                ):
                    continue
                sign = -1 if move.move_type == "out_refund" else 1
                qty = line.quantity
                discount_total = (
                    (line.price_unit * qty - line.price_subtotal) * sign
                )
                currency = move.currency_id
                company_currency = self.company_id.currency_id
                invoice_date = move.invoice_date
                line_values.append(
                    {
                        "wizard_id": self.id,
                        "date": invoice_date,
                        "order_number": move.invoice_origin or "",
                        "category": line.product_id.categ_id.display_name,
                        "product_name": line.product_id.display_name,
                        "default_code": line.product_id.default_code or "",
                        "quantity": qty * sign,
                        "price_unit": currency._convert(
                            line.price_unit,
                            company_currency,
                            self.company_id,
                            invoice_date,
                        ),
                        "discount_percent": line.discount,
                        "discount_total": currency._convert(
                            discount_total,
                            company_currency,
                            self.company_id,
                            invoice_date,
                        ),
                        "subtotal": currency._convert(
                            line.price_subtotal * sign,
                            company_currency,
                            self.company_id,
                            invoice_date,
                        ),
                        "total": currency._convert(
                            line.price_total * sign,
                            company_currency,
                            self.company_id,
                            invoice_date,
                        ),
                    }
                )
        if not line_values:
            raise exceptions.UserError(
                _("No Damm product sales match the selected dates.")
            )
        self.env["damm.sales.summary.line"].create(line_values)
        return {
            "type": "ir.actions.act_window",
            "name": _("Vendes i descomptes per mes"),
            "res_model": "damm.sales.summary.line",
            "view_mode": "tree",
            "views": [
                (
                    self.env.ref("damm_integration.view_damm_sales_summary_tree").id,
                    "tree",
                )
            ],
            "search_view_id": self.env.ref(
                "damm_integration.view_damm_sales_summary_search"
            ).id,
            "domain": [("wizard_id", "=", self.id)],
            "context": {"search_default_group_by_month": 1},
            "target": "current",
        }

    def action_download_excel(self):
        self.ensure_one()
        self.action_view_report()
        lines = self.env["damm.sales.summary.line"].search(
            [("wizard_id", "=", self.id)], order="date, order_number, id"
        )
        return self._download_excel(lines)

    def _download_excel(self, lines):
        self.ensure_one()
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})
        sheet = workbook.add_worksheet("Vendes i descomptes")
        headers = [
            "Data",
            "Núm. comanda",
            "Categoria del producte",
            "Nom del producte",
            "Referència interna",
            "Quantitat",
            "Preu unitari",
            "Descompte %",
            "Descompte línia",
            "Subtotal",
            "Total",
        ]
        header_format = workbook.add_format({"bold": True, "bg_color": "#D9EAD3"})
        date_format = workbook.add_format({"num_format": "dd/mm/yyyy"})
        number_format = workbook.add_format({"num_format": "0.00"})
        percent_format = workbook.add_format({"num_format": '0.##"%"'})
        total_format = workbook.add_format({"bold": True, "top": 1})
        money_total_format = workbook.add_format(
            {"bold": True, "top": 1, "num_format": "#,##0.00"}
        )
        for column, title in enumerate(headers):
            sheet.write(0, column, title, header_format)
        widths = [13, 20, 28, 32, 20, 12, 15, 12, 16, 15, 15]
        for column, width in enumerate(widths):
            sheet.set_column(column, column, width)
        row = 1
        month = None
        subtotal_sum = total_sum = 0.0
        currency = self.company_id.currency_id

        def write_month_total(month_key):
            nonlocal row, subtotal_sum, total_sum
            if month_key is None:
                return
            sheet.write(row, 0, _("Total %s") % month_key, total_format)
            sheet.write_number(row, 9, currency.round(subtotal_sum), money_total_format)
            sheet.write_number(row, 10, currency.round(total_sum), money_total_format)
            row += 1

        for line in lines:
            line_month = line.date.strftime("%Y-%m")
            if month is not None and line_month != month:
                write_month_total(month)
                subtotal_sum = total_sum = 0.0
            month = line_month
            sheet.write_datetime(row, 0, fields.Date.to_date(line.date), date_format)
            sheet.write(row, 1, line.order_number)
            sheet.write(row, 2, line.category)
            sheet.write(row, 3, line.product_name)
            sheet.write(row, 4, line.default_code)
            sheet.write_number(row, 5, line.quantity, number_format)
            sheet.write_number(row, 6, line.price_unit, number_format)
            sheet.write_number(row, 7, line.discount_percent, percent_format)
            sheet.write_number(row, 8, line.discount_total, number_format)
            sheet.write_number(row, 9, line.subtotal, number_format)
            sheet.write_number(row, 10, line.total, number_format)
            subtotal_sum += line.subtotal
            total_sum += line.total
            row += 1
        write_month_total(month)
        sheet.freeze_panes(1, 0)
        workbook.close()
        self.excel_name = "Vendes_i_descomptes_Damm_%s_%s.xlsx" % (
            self.date_start.strftime("%Y%m%d"),
            self.date_end.strftime("%Y%m%d"),
        )
        self.excel_data = base64.b64encode(output.getvalue())
        return {
            "type": "ir.actions.act_url",
            "url": "/web/content?model=%s&id=%s&field=excel_data&filename_field=excel_name&download=true"
            % (self._name, self.id),
            "target": "self",
        }


class DammSalesSummaryLine(models.TransientModel):
    _name = "damm.sales.summary.line"
    _description = "Damm monthly sales and discounts report line"
    _order = "date, order_number, id"

    wizard_id = fields.Many2one(
        "damm.sales.summary.wizard", required=True, ondelete="cascade"
    )
    date = fields.Date(required=True, string="Data")
    order_number = fields.Char(string="Núm. comanda")
    category = fields.Char(string="Categoria del producte")
    product_name = fields.Char(string="Nom del producte")
    default_code = fields.Char(string="Referència interna")
    quantity = fields.Float(
        string="Quantitat",
        digits="Product Unit of Measure",
        group_operator="sum",
    )
    currency_id = fields.Many2one(
        "res.currency", related="wizard_id.company_id.currency_id", store=True
    )
    price_unit = fields.Monetary(string="Preu unitari", currency_field="currency_id")
    discount_percent = fields.Float(string="Descompte %", digits=(16, 2))
    discount_total = fields.Monetary(
        string="Descompte línia", currency_field="currency_id"
    )
    subtotal = fields.Monetary(string="Subtotal", currency_field="currency_id")
    total = fields.Monetary(string="Total", currency_field="currency_id")
