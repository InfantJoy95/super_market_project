from odoo import fields, models, api


class SuperMarket(models.Model):
    _name = 'super.market'
    _rec_name="branch_name"
    _description = 'Manage supermarket details'

    super_market_branch_no = fields.Char(string="Branch No")
    branch_name = fields.Char(string='Branch')
    address = fields.Html(string="Address")
    contact = fields.Char(string="Contact", size=10)
    employee_ids = fields.One2many("employee", "super_market_branch_id", string="Employes")

    # @api.model
    # def create(self,vals):
    #     print(f"created valses{vals}")
    # def specialCommand(self):
    #