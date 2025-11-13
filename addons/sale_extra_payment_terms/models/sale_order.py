# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    extra_payment_term_id = fields.Many2one(
        comodel_name='account.payment.term',
        string="Extra Payment Terms",
        check_company=True,
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]",
        help="Additional payment terms that can be used as a secondary option.")

