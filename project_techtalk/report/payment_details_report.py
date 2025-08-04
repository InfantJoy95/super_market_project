from odoo import models,fields,api
from odoo.exceptions import ValidationError

class payment_details_report(models.AbstractModel):

    _name = 'report.project_techtalk.payment_details_report'
    _description = "creating report for payment details"


    @api.model
    def _get_report_values(self,docids,data=None):

        context = data['context']
        docs = self.env[context['active_model']].sudo().browse(context['active_id'])

        domain = []
        if docs.is_not_paid and docs.is_paid:
            domain = []
        elif docs.is_paid:
            domain = [('due_amount', '=', 0)]
        elif docs.is_not_paid:
            domain = [('due_amount', '!=', 0)]
        elif not docs.is_paid and not docs.is_not_paid:
            raise ValidationError("Select any one option")
        trainee_records = self.env['techtalk.trainee'].sudo().search(domain)
        if not data:
            raise ValidationError("No Data")
        return{
            'doc_ids':docids,
            'docs':docs,
            'data':data,
            'traine_records': trainee_records
        }