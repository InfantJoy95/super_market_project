from odoo import fields, models, api

class TraineeTest(models.Model):
    _name = 'techtalk.traineetest'
    _description = 'Manageing trainee marks of three test and final persentage '

    trainer_id = fields.Many2one('techtalk.staff', string="Trainer Name")
    course_id = fields.Many2one('techtalk.course', string='Course')
    trainee_id = fields.Many2one('techtalk.trainee', string='Trainee ID')
    examDate = fields.Date(string='Date')
    mark = fields.Integer(string='Mark')
    max_mark = fields.Integer(default=100, string="Max-Mark", readonly=1)
    exam = fields.Selection([
        ('first', 'First'),
        ('second', 'Second'),
        ('third', 'Third')
    ])

    @api.model
    def create(self, vals):
        record = super().create(vals)

        # Get all test records for the same trainee and course
        tests = self.search([
            ('trainee_id', '=', record.trainee_id.id),
            ('course_id', '=', record.course_id.id)
        ])

        if len(tests.filtered(lambda r: r.exam in ['first', 'second', 'third'])) == 3:
            total = sum(tests.mapped('mark'))
            percentage = (total / (record.max_mark * 3)) * 100
            if percentage >= 90:
                grade = 'A'
            elif percentage >= 75:
                grade = 'B'
            elif percentage >= 60:
                grade = 'C'
            else:
                grade = 'F'

            existing_certificate = self.env['techtalk.certificate'].search([
                ('trainee_id', '=', record.trainee_id.id),
                ('course_id', '=', record.course_id.id)
            ], limit=1)

            if not existing_certificate:
                self.env['techtalk.certificate'].create({
                    'trainee_id': record.trainee_id.id,
                    'course_id': record.course_id.id,
                    'percentage': percentage,
                    'grade': grade
                })

        return record