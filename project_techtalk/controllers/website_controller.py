from odoo import http
from odoo.http import request


class WebsiteController(http.Controller):

    @http.route('/website/techtalk', type='http', auth='public', methods=['GET'])
    def techtalk_website(self, **kwargs):
        company_data = request.env['techtalk.company'].sudo().search([])
        print(company_data)
        course_data = request.env['techtalk.course'].sudo().search([])
        return request.render("project_techtalk.websit_techtalk_template",{
            'company_data':company_data,
            'course_data':course_data
        })
