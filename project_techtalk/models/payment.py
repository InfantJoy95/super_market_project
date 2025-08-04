from odoo import fields,models,api
from datetime import date,datetime
from odoo.exceptions import ValidationError
class payment(models.Model):

    _name = 'techtalk.payment'
    _description = 'maintaing payment details'

    @api.constrains('amount')
    def amount_validation(self):
        if self.amount < 0 :
            raise ValidationError("invalid amount")


    bill_Number = fields.Char(string="Bill Number",readonly=1)
    paying_date = fields.Date(string ="Date",default=fields.Date.context_today)
    trainee_id = fields.Many2one('techtalk.trainee',string="Trainee ID")
    payment_type = fields.Selection([
        ('full_Payment','Full Payment'),
        ('installment','Installment')
    ],string="Payment Type")
    amount = fields.Integer(string="Amount")
    course_fee = fields.Integer(compute="find_course_fee",string="Course Fee",store=True)
    balance = fields.Integer(string="Balance",compute="compute_balance",store=True)

    # @api.model
    # def create(self, vals):
    #     vals['bill_Number'] = self.env['ir.sequence'].next_by_code("techtalk.payment")
    #     return super(payment, self).create(vals)

    @api.depends('trainee_id')
    def find_course_fee(self):
        for rec in self:
            if rec.trainee_id and rec.trainee_id.course_id:
                rec.course_fee = rec.trainee_id.course_id.fee
            else:
                rec.course_fee = 0

    @api.depends('trainee_id','amount')
    def compute_balance(self):
        for rec in self:
            total_paid = 0
            if rec.trainee_id:
                payments=self.env['techtalk.payment'].search([
                    ('trainee_id','=',rec.trainee_id.id),
                    ('id','!=',rec.id)
                ])
                total_paid=sum(p.amount for p in payments)
            course_fee = rec.course_fee or 0
            current_payment = rec.amount or 0
            rec.balance = course_fee - (total_paid + current_payment)
            if(rec.balance < 0):
                raise ValidationError(f"Extra amount given{rec.balance}")

