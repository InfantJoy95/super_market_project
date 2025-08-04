from odoo import fields,models

class Company(models.Model):
    _name = 'techtalk.company'
    _description = 'maintaining comany'

    name = fields.Char(string="Name")
    address = fields.Text(string = "Address")
    contact = fields.Char(string = "Contact")
    email = fields.Char(string = "Email ID")
    about = fields.Text(string = "About Company")
    staff_ids = fields.One2many('techtalk.staff','company_id',string='staff')
