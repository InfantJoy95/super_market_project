from odoo import models, fields

class MyUsers(models.Model):
    _inherit = 'res.users'

    trainee_id = fields.Many2one('techtalk.trainee', string='Trainee')
    trainer_id = fields.Many2one('techtalk.staff',string='Trainer')


