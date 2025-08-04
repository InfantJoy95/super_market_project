from odoo import models, fields,api
from odoo.exceptions import ValidationError

class Attendence(models.Model):
    _name = 'trainee.attendence'
    _description = 'maintaining trainee attendence details'

    trainee_id = fields.Many2one('techtalk.trainee',String="Trainee ID",required=True)
    attendence_date = fields.Date(string="Date",readonly=True)
    is_absent_morning = fields.Boolean(string="Morning",store=True)
    is_absent_afternoon = fields.Boolean(string="AfterNoon",store=True)


    @api.constrains('trainee_id', 'attendence_date')
    def _check_unique_attendance(self):
        for i in self:
            domain=[
                ('id','!=',i.id),
                ('trainee_id.id','=',i.trainee_id.id),
                ('attendence_date','=',i.attendence_date)
            ]
            existing = self.search(domain,limit=1)
            if existing:
                raise ValidationError("ERROR")

