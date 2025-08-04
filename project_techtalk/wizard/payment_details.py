from odoo import fields, models, api
import json
from odoo.exceptions import ValidationError


class payment_details(models.TransientModel):
    _name = 'tecktalk.payment_details'
    _description = 'finding who is paid who is not paid'

    is_paid = fields.Boolean(string="Paid")
    is_not_paid = fields.Boolean(string="Not Paid")
    trainee_ids = fields.One2many('techtalk.trainee_payment_details', 'wizard_id', string='Trainee', readonly=1)

    def print_report(self):
        return self.env.ref('project_techtalk.action_payment_details_report').report_action(self)


class list_of_trainee(models.TransientModel):
    _name = 'techtalk.trainee_payment_details'

    wizard_id = fields.Many2one('tecktalk.payment_details', string="ID")
    trainee_id = fields.Char(string="Trainee ID")
    fullName = fields.Char(string="Name")
    course = fields.Char(string="Course")
    fee = fields.Integer(string="Fee")
    due = fields.Integer(string="Due")
