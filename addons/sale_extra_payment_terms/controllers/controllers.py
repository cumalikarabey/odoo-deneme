# from odoo import http


# class SaleExtraPaymentTerms(http.Controller):
#     @http.route('/sale_extra_payment_terms/sale_extra_payment_terms', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_extra_payment_terms/sale_extra_payment_terms/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_extra_payment_terms.listing', {
#             'root': '/sale_extra_payment_terms/sale_extra_payment_terms',
#             'objects': http.request.env['sale_extra_payment_terms.sale_extra_payment_terms'].search([]),
#         })

#     @http.route('/sale_extra_payment_terms/sale_extra_payment_terms/objects/<model("sale_extra_payment_terms.sale_extra_payment_terms"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_extra_payment_terms.object', {
#             'object': obj
#         })

