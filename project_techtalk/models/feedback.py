from odoo import fields,models,api

class feedback(models.Model):
    _name = "techtalk.feedback"
    _description = 'collecting feedback from student to improve'

    feedback_ids = fields.One2many('techtalk.trainee','feed_back_id',string="Trainee ID")
    trainee_id = fields.Many2one('techtalk.trainee',string="Trainee ID")
    course = fields.Many2one('techtalk.course',string="Course",readonly=1,compute="find_course")
    today_date = fields.Date(default=fields.Date.context_today,string="Date")
    rateing = fields.Selection(
        selection=[
            ('1', '★☆☆☆☆'),
            ('2', '★★☆☆☆'),
            ('3', '★★★☆☆'),
            ('4', '★★★★☆'),
            ('5', '★★★★★')
        ],
        string="Rating",
        required=True
    )
    comment = fields.Text(string="Comment")

    @api.depends('trainee_id')
    def find_course(self):
        for rec in self:
            if rec.trainee_id and rec.trainee_id.course_id:
                rec.course = rec.trainee_id.course_id
            else:
                rec.course = False