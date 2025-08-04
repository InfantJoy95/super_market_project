from odoo import fields, models, api
from datetime import date, datetime
from odoo.exceptions import ValidationError


class MarkEntryWizard(models.TransientModel):
    _name = 'mark.entry.wizard'
    _description = 'Giving mark through wizard data will store in traineeTest'

    trainer_id = fields.Many2one('techtalk.staff', string="Trainer Name")
    course_id = fields.Many2one('techtalk.course', string='Course')
    trainee_id = fields.Many2one('techtalk.trainee', string='Trainee ID')
    examDate = fields.Date(string='Date', required=True)
    mark = fields.Integer(string='Mark')
    max_mark = fields.Integer(default=100, string="Max-Mark", readonly=1)
    exam = fields.Selection([
        ('first', 'First'),
        ('second', 'Second'),
        ('third', 'Third')
    ])

    @api.constrains('examDate')
    def examDateValidation(self):
        curent_date = date.today()
        print(curent_date)

        for rec in self:
            if rec.examDate and rec.examDate > curent_date:
                raise ValidationError('Invalid Date.Check the date')

    @api.constrains('mark')
    def mark_validation(self):
        for rec in self:
            if rec.mark <= 0 or rec.mark > 100:
                raise ValidationError(f'Invalid Mark: {rec.mark}. Mark must be between 1 and 100.')


    @api.onchange('trainer_id')
    def onchange_trainer_id(self):
        self.course_id = False

    def save(self):
        count = self.env['techtalk.traineetest'].sudo().search_count([
            ('trainee_id', '=', self.trainee_id.id),
            ('exam', '=', self.exam)
        ])
        if count > 0:
            raise ValidationError(f'this trainee have record for {self.exam} exam')
        else:
            for rec in self:
                vals = {
                    'trainer_id': rec.trainer_id.id,
                    'course_id': rec.course_id.id,
                    'trainee_id': rec.trainee_id.id,
                    'examDate': rec.examDate,
                    'mark': rec.mark,
                    'max_mark': rec.max_mark,
                    'exam': rec.exam,
                }
                self.env['techtalk.traineetest'].sudo().create(vals)


 # @api.onchange('trainer_id')
    # def onchange_trainer(self):
    #     for rec in self:
    #         if rec.trainer_id:
    #             data = rec.trainer_id.course_id
    #             print(data)
    #


    # @api.onchange('course_id')
    # def onchange_course_id(self):
    #     for rec in self:
    #         if rec.course_id:
    #             return {
    #                 'domain': {
    #                     'trainee_id': [('course_id', '=', self.course_id.id)]
    #                 }
    #             }
