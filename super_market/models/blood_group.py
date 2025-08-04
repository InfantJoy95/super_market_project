from odoo import fields,models,api

class BloodGroup(models.Model):
    _name= 'blood.group'
    _rec_name = 'blood_group_name'
    _description = 'for data file test i am creating'

    blood_group_name = fields.Char(string="Blood Group")
    