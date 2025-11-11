# -*- coding: utf-8 -*-
# from odoo import http


# class InfsEcommerce(http.Controller):
#     @http.route('/infs_ecommerce/infs_ecommerce', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/infs_ecommerce/infs_ecommerce/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('infs_ecommerce.listing', {
#             'root': '/infs_ecommerce/infs_ecommerce',
#             'objects': http.request.env['infs_ecommerce.infs_ecommerce'].search([]),
#         })

#     @http.route('/infs_ecommerce/infs_ecommerce/objects/<model("infs_ecommerce.infs_ecommerce"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('infs_ecommerce.object', {
#             'object': obj
#         })

