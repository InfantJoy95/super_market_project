from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date,datetime

class Customer(models.Model):
    _name = "customer.details"
    _rec_name = "name"
    _description = "manage customer details."

    name = fields.Char('Name', size=50)
    dob = fields.Date("Date of Birth")
    age = fields.Integer('age')
    street = fields.Char("Door Number & street ")
    city = fields.Char("City")
    town = fields.Char("Town")
    district = fields.Char("District")
    state = fields.Char("State")
    cart_ids = fields.One2many('cart.details', 'customer_id', string="Orders")

    @api.constrains('name')
    def check_name(self):
        for i in self:
            if not i.name.isalpha():
                raise ValidationError("Name must not contain digits or special characters")

    @api.onchange('dob')
    def age_calculation(self):
        for i in self:
            if i.dob:
                print(i.dob)
                today = date.today()
                i.age = today.year - dob.year
                return i.age