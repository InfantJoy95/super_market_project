from odoo import models, fields, api


class Employee(models.Model):
    _name = 'employee'
    _description = 'Employee'

    employee_unique_id = fields.Char(string="Employee ID", readonly=1)
    first_name = fields.Char(string="First Name", size=20)
    last_name = fields.Char(string="Last Name", size=20)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string="Gender")
    dob = fields.Date(string="Date Of Birth")
    contact = fields.Char(string="Contact", size=10)
    address = fields.Text(string="Primary Address")
    address_second = fields.Html(string="Secondary Address")
    photo = fields.Binary(string="Photo")
    qualification = fields.Char(string="Qualiication")
    role = fields.Selection([
        ('delivary', 'Delivery'),
        ('invoice', 'Invoice')
    ], string="Job Role")
    proff = fields.Binary(string="ID Proof")
    addar_card_number = fields.Char(string="Addar Card No", size=12)
    salary = fields.Integer(string="salary")
    super_market_branch_id = fields.Many2one('super.market',string="SuperMarket Branch")


    @api.model
    def create(self, vals):
        vals['employee_unique_id'] = self.env['ir.sequence'].next_by_code("employee")
        return super(Employee,self).create(vals)


    def send_message(self):
        print("i have success fully send a message")