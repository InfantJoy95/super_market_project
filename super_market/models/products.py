from odoo import fields, models, api

class Product(models.Model):
    _name = "product.details"
    _rec_name = "product_name"
    _description = "manage product details"

    product_unique_number = fields.Char(string="ID")
    product_name = fields.Char(string="Product")
    price = fields.Integer(string="Price")
    quntity = fields.Integer(string="Quntity")
    add_card = fields.Boolean(string="Add to Cart")
    photo = fields.Binary(string="Photo")
    cart_id = fields.Many2one('cart.details','Cart')
#     create function when product is in single digit order in time
