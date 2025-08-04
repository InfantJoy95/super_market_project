from odoo import fields, models, api


class TraineeCertificate(models.Model):
    _name = 'techtalk.certificate'
    _description = 'Certificate for trainees who completed tests'

    trainee_id = fields.Many2one('techtalk.trainee', string='Trainee')
    course_id = fields.Many2one('techtalk.course', string='Course')
    percentage = fields.Float(string='Percentage')
    grade = fields.Selection([
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('F', 'Fail')
    ], string='Grade')
