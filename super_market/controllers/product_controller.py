from odoo import http
from odoo.http import request
from odoo.exceptions import ValidationError

class ProductController(http.Controller):

    @http.route('/super_market/products',type='http',auth='public',methods=['GET'])
    def product_availble(self,**kargs):

        product_list = request.env['product.details'].sudo().search([])
        print("__________________________\n",product_list)
        return request.render('super_market.product_avaliable_template_id',{'product_list':product_list})