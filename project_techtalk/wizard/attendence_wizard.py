from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date


class AttendenceWizard(models.TransientModel):
    _name = 'techtalk.attendence.wizard'
    _description = 'createing attendence in wizard to load trainee details to give status'

    trainer_id = fields.Many2one('techtalk.staff', string="Trainer", domain=[('role', '=', 'trainer')])
    course_id = fields.Many2one('techtalk.course', string="Course")
    attendence_date = fields.Date(default=fields.Date.context_today, string="Date", readonly=1)
    trainee_list_ids = fields.One2many('techtalk.trainee_list', 'trainee_list_id', string="List")

    @api.onchange('course_id')
    def onchange_to_fetch(self):
        print("Selected Course:", self.course_id)
        data = []
        if self.course_id:
            trainee_list = self.env['techtalk.trainee'].sudo().search([('course_id', '=', self.course_id.id)])
            for rec in trainee_list:
                data.append((0, 0, {
                    'trainee_id': rec.id,
                    'name': rec.fullName,
                    'is_absent_morning': '',
                    'is_absent_afternoon': '',
                }))
            self.trainee_list_ids = False
            self.trainee_list_ids = data

    def save_attendence(self):
        if self.trainee_list_ids:
            for i in self.trainee_list_ids:
                domain = [
                    ('id', '!=', i.id),
                    ('trainee_id.id', '=', i.trainee_id),
                    ('attendence_date', '=', self.attendence_date)
                ]
                existing = self.env['trainee.attendence'].sudo().search(domain, limit=1)
                if existing:
                    raise ValidationError("ERROR")
                else:
                    self.env['trainee.attendence'].sudo().create(
                        {
                            'trainee_id': i.trainee_id,
                            'attendence_date': self.attendence_date,
                            'is_absent_morning': i.is_absent_morning,
                            'is_absent_afternoon': i.is_absent_afternoon,
                        }
                    )


class list_out_trainee(models.TransientModel):
    _name = 'techtalk.trainee_list'

    trainee_list_id = fields.Many2one('techtalk.attendence.wizard', string='Trainee')
    trainee_id = fields.Char(string='ID')
    name = fields.Char(string='Name')
    is_absent_morning = fields.Boolean(string="Morning", store=True)
    is_absent_afternoon = fields.Boolean(string="Afternoon", store=True)
