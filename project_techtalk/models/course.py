from odoo import fields, models,api

class course(models.Model):
    _name = 'techtalk.course'
    _rec_name = 'course_Name'
    _description = "course provding information maintaining"

    course_id = fields.Char(string='Course code')
    course_Name = fields.Char(string="Course")
    description = fields.Text(string="Description")
    fee = fields.Integer(string="Fee")
    course_ids = fields.One2many('techtalk.trainee', 'course_id', string="Course ID", readonly=1)
    trainers_ids = fields.Many2many('techtalk.staff', 'course_trainers_rel', 'course_id', 'trainer_id',
                                    string='trainers')

    @api.model
    def create(self, vals):
        vals['course_id'] = self.env['ir.sequence'].next_by_code("techtalk.course")
        return super(course, self).create(vals)
