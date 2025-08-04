import base64
import re
from odoo import http
from odoo.http import request
from odoo.exceptions import ValidationError


class registration_controller(http.Controller):

    @http.route('/techtalk/registeration', type='http', auth='public', methods=["GET"])
    def techtalk_registeration_form(self, **kwargs):

        course_list = request.env['techtalk.course'].sudo().search([])
        return request.render('project_techtalk.registeration_form_template', {'course_list': course_list})

    @http.route('/techtalk/registeration/submit', type='http', auth='public', methods=["POST"], website=True,
                csrf=False)
    def techtalk_registeration_submit(self, **post):
        if request.httprequest.method == "POST":
            try:
                errors = []

                adhaar = post.get('adhaar_no')
                if not adhaar or not adhaar.isdigit() or len(adhaar) != 12:
                    errors.append("Aadhaar number must be exactly 12 digits.")

                contact = post.get('contact')
                if not contact or not contact.isdigit() or len(contact) != 10:
                    errors.append("Contact number must be 10 digits.")

                email = post.get('email')
                email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                if not email or not re.match(email_regex, email):
                    errors.append("Please enter a valid email address.")

                photo_file = request.httprequest.files.get('photo')
                photo_data = False

                if photo_file:
                    photo_data = base64.b64encode(photo_file.read()) if photo_file else False

                count = request.env['techtalk.registration'].sudo().search_count(
                    [('adhaar_no', '=', post.get('adhaar_no'))])
                if count == 1:
                    errors.append("Adaar Number already Existed")
                if errors:
                    return request.render("project_techtalk.registeration_form_template", {
                        'errors': errors,
                        'course_list': request.env['techtalk.course'].sudo().search([]),
                        'values': post
                    })

                fullName = post.get('fullName')
                dob = post.get('dob')
                gender = post.get('gender')
                qualification = post.get('qualification')
                course = post.get('course')
                address = post.get('address')
                contact = contact
                email = email
                adhaar_no = adhaar
                photo = photo_data

                request.env['techtalk.registration'].sudo().create({
                    'fullName': fullName,
                    'dob': dob,
                    'gender': gender,
                    'qualification': qualification,
                    'course_id': course,
                    'address': address,
                    'contact': contact,
                    'email': email,
                    'adhaar_no': adhaar_no,
                    'photo': photo
                })
                # data = request.env['techtalk.registration'].sudo().browse(id)
                # print(data)
                return request.render('project_techtalk.success_template')
            except ValidationError as e:
                return e
