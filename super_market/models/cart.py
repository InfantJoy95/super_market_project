from odoo import models, fields, api

class Cart(models.Model):
    _name = 'cart.details'
    _rec_name = "cart_serial_no"
    _description = 'manage cart details'

    cart_serial_no = fields.Char("cart numer")
    products_ids = fields.One2many('product.details','cart_id',string="Products")
    total = fields.Integer("Total")
    is_packed = fields.Boolean("Packed to Delivery")
    customer_id = fields.Many2one('customer.details',string='Customer Order')
    # customer address delivery boy details