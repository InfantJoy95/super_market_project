from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date, datetime
import re


class Staff(models.Model):
    _name = 'techtalk.staff'
    _rec_name = 'name'
    _description = 'Maintain staff details'

    @api.depends('dob')
    def age_calculation(self):
        for rec in self:
            today = date.today()
            if rec.dob:
                rec.age = today.year - rec.dob.year - ((today.month, today.day) < (rec.dob.month, rec.dob.day))
                return rec.age
            else:
                rec.age = 0
                return rec.age

    @api.constrains('email')
    def email_validation(self):
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        for rec in self:
            if rec.email and not re.match(email_regex, rec.email):
                raise ValidationError("please Enter the valid mail ID")

    @api.constrains('contact')
    def contact_validation(self):
        for rec in self:
            if rec.contact:
                if not rec.contact.isdigit() or len(rec.contact) != 10:
                    raise ValidationError("Contact number must be 10 digits")

    @api.constrains('dob')
    def dob_validation(self):
        for rec in self:
            if rec.dob > date.today():
                raise ValidationError("invalid Date of Birth")

    name = fields.Char(string="Full Name")
    trainer_id = fields.Char(string="Trainer ID")
    dob = fields.Date(string="Date of Birth")
    age = fields.Integer(compute="age_calculation", string="Age", store=True)
    gender = fields.Selection([('Male', 'Male'), ('Female', 'Female')], string="Gender")
    qualification = fields.Char(string="Qualification")
    address = fields.Text(string="Address")
    contact = fields.Char(string="Contact")
    email = fields.Char(string="Email")
    role = fields.Selection([
        ('hr', 'HR'),
        ('trainer', 'Trainer'),
        ('accountant', 'Accountant')
    ])
    company_id = fields.Many2one('techtalk.company', string='Company')
    course_ids = fields.Many2many(
        'techtalk.course',
        'course_trainers_rel',
        'trainer_id',
        'course_id',
        string="Teaching Courses"
    )
    staff_photo = fields.Binary(string="Staff Photo")

    @api.model
    def create(self, vals):
        vals['trainer_id'] = self.env['ir.sequence'].next_by_code("techtalk.staff")

        staff = super(Staff, self).create(vals)

        name = vals.get('name')
        email = vals.get('email')
        print(f"*************id -------->>>>>>> {id}<<<<<<<<<<<<********************")
        if name and email:
            group_ids = []
            # asign role
            if vals.get('role') == 'hr':
                group_ids.append(self.env.ref('project_techtalk.advance_level_group_at_techtalk').id)
                print("Hr group is asigne")
            elif vals.get('role') == 'trainer':
                group_ids.append(self.env.ref('project_techtalk.mid_level_group_at_techtalk').id)
                print("Trainer group is asigned")
            elif vals.get('role') == 'accountant':
                print("Acountant role is asigned")
                group_ids.append(self.env.ref('project_techtalk.techtalk_system_accountant_group').id)
            else:
                # if false asign basic role
                group_ids.append(self.env.ref('base.group_user').id)

            odoo_user = self.env['res.users'].sudo().create({
                'name': name,
                'login': email,
                'password': email,
                'trainer_id': staff.id,
                'groups_id': [(6, 0, group_ids)]
            })
            if odoo_user:
                print("User is created success fully")
        return staff
