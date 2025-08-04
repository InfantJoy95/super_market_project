from odoo import models, api
import base64
import imghdr


class CertificateReport(models.AbstractModel):
    _name = 'report.project_tecktalk.certificate_tempate'
    _description = 'creating cerificate'

    @api.model
    def _get_report_values(self, docids, data=None):
        context = data['context']
        docs = self.env['techtalk.certificate'].sudo().browse(context['active_id'])
        # trainees = self.env['techtalk.trainee'].search([('id', 'in', trainee_ids)])

        # photo_data = None
        # mime_type = None
        #
        # trainee = docs.trainee_id
        # if trainee.photo:
        #     try:
        #         image_bytes = base64.b64decode(trainee.photo)
        #         mime_type = imghdr.what(None, h=image_bytes)
        #         if mime_type == 'jpeg':
        #             mime_type = 'jpg'
        #         photo_data = trainee.photo
        #     except Exception as e:
        #         photo_data = None
        #         mime_type = None
        # trainee_photos = self.env['techtalk.trainee'].sudo().search([('trainee_id','=',docs.trainee_id])
        # # Process images for better display
        # trainee_photos = []
        # for trainee in trainees:
        #     if trainee.photo:
        #         # Resize and optimize the image for the report
        #         image_data = image_process(trainee.photo, size=(300, 300))
        #         trainee_photos.append({
        #             'id': trainee.id,
        #             'photo': image_data
        #         })
        # 'trainee_photos': trainee_photos
        # print(photo_data)
        #
        # 'photo_data': photo_data,
        # 'photo_type': mime_type or 'png',
        return {
            'docids': docids,
            'docs': docs,
        }
