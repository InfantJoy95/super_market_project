import re
from os import write
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from odoo.exceptions import ValidationError
from odoo import models, fields, api
from datetime import date, datetime


class Registeration(models.Model):
    _name = 'techtalk.registration'
    _description = 'maintaining registeration information'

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

    @api.constrains('adhaar_no')
    def adhaar_no_validation(self):
        for rec in self:
            if rec.adhaar_no:
                if not rec.adhaar_no.isdigit() or len(rec.adhaar_no) != 12:
                    raise ValidationError("Aadhaar number must be exactly 12 digits.")

    @api.constrains('contact')
    def contact_validation(self):
        for rec in self:
            if rec.contact:
                if not rec.contact.isdigit() or len(rec.contact) != 10:
                    raise ValidationError("Contact number must be 10 digits")

    registeration_id = fields.Char(string="Registeration Number", readonly=1)
    fullName = fields.Char(string="Full Name")
    dob = fields.Date(string="Date Of Birth")
    age = fields.Integer(string="Age", compute='age_calculation', store=True)
    gender = fields.Selection([('Male', 'Male'), ('Female', 'Female')], string="Gender")
    qualification = fields.Char(string="Qualification")
    course_id = fields.Many2one('techtalk.course', string="Course")
    address = fields.Text(string="Address")
    contact = fields.Char(string="Contact")
    email = fields.Char(string="Email")
    adhaar_no = fields.Char(string="Adhaar Number", required=True)
    status = fields.Selection(
        [('Approved', 'Approved'),
         ('Rejected', 'Rejected'),
         ('Draft', 'Draft')],
        string="Status", default='Draft')
    photo = fields.Binary(string="Up Load Photo")

    @api.model
    def create(self, vals):

        vals['registeration_id'] = self.env['ir.sequence'].next_by_code("techtalk.registration")
        return super(Registeration, self).create(vals)

    def approve_action(self):
        template = self.env.ref('project_techtalk.send_mail_aproved_applicant')
        self.status = "Approved"

        for rec in self:
            if rec.status == "Approved":
                print("Trainee is approved")

                # Prevent duplicate trainees
                existing = self.env['techtalk.trainee'].search([
                    ('adhaar_no', '=', rec.adhaar_no)
                ], limit=1)

                if not existing:
                    try:

                        record_id = self.env['techtalk.trainee'].create({
                            'trainee_id': rec.registeration_id,
                            'fullName': rec.fullName,
                            'dob': rec.dob,
                            'age': rec.age,
                            'gender': rec.gender,
                            'qualification': rec.qualification,
                            'course_id': rec.course_id.id,
                            'address': rec.address,
                            'contact': rec.contact,
                            'adhaar_no': rec.adhaar_no,
                            'email': rec.email,
                            'photo': rec.photo,
                        })

                        print("Trainee and user created.")
                        print(record_id)
                        # Creating res.user once button is clicked ofter trainee is created
                        name = rec.fullName
                        email = rec.email
                        if name and email:
                            odoo = self.env['res.users'].sudo().create({
                                'name': name,
                                'login': email,
                                'password': email,
                                'groups_id': [(6, 0, [
                                    self.env.ref('project_techtalk.low_level_group_at_techtalk').id,
                                ])],
                                'trainee_id': record_id.id
                            })

                            if odoo:
                                print(f"user->>{name} is created")
                            else:
                                print("Faild to create")
                        # process is End for create user
                    except Exception as e:
                        print("ERROR", str(e))
            else:
                print("Not approved")

            # Send approval email
            template.with_context(lang='en_US').send_mail(rec.id, force_send=True)

    def draft_action(self):
        self.status = "Draft"

    def reject_action(self):
        self.status = "Rejected"
        trainee_id = self.env['techtalk.trainee'].sudo().search([('adhaar_no', '=', self.adhaar_no)], limit=1)
        if trainee_id:
            trainee_id.sudo().unlink()
