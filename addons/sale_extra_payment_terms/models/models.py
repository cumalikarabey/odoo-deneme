# from odoo import models, fields, api


# class sale_extra_payment_terms(models.Model):
#     _name = 'sale_extra_payment_terms.sale_extra_payment_terms'
#     _description = 'sale_extra_payment_terms.sale_extra_payment_terms'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

