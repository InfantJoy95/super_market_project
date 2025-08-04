from odoo import fields, models, api


class Trainee(models.Model):
    _name = "techtalk.trainee"
    _rec_name = 'fullName'
    _description = "maintaining trainee's details"

    trainee_id = fields.Char(string="Trainee ID", readonly=1)
    fullName = fields.Char(string="Full Name")
    # user_id = fields.Many2one('res.users', string="Related User")
    dob = fields.Date(string="Date Of Birth")
    age = fields.Integer(string="Age")
    gender = fields.Selection([('Male', 'Male'), ('Female', 'Female')], string="Gender")
    qualification = fields.Char(string="Qualification")
    course_id = fields.Many2one('techtalk.course', string="Course")
    address = fields.Text(string="Address")
    contact = fields.Char(string="Contact")
    email = fields.Char(string="Email")
    adhaar_no = fields.Char(string="Adhaar Number")
    photo = fields.Binary(string="Up Load Photo", max_width=50, max_height=70)
    course_amount = fields.Integer(string="Course Fee", related='course_id.fee', store=True)
    paid_amount = fields.Integer(string="Paid", compute='_compute_paid_amount', store=True)
    due_amount = fields.Integer(string="Due", compute="_compute_due_amount", store=True)
    transaction_ids = fields.One2many('techtalk.payment', 'trainee_id', string="Transaction",readonly=1)
    feed_back_id = fields.Many2one('techtalk.feedback',string="FeedBack",readonly=1)
    attendence_ids=fields.One2many('trainee.attendence','trainee_id',string='Attendence')
    mark_details_ids = fields.One2many('techtalk.traineetest','trainee_id',string='Marks Details')


    @api.depends('transaction_ids.amount')
    def _compute_paid_amount(self):
        for rec in self:
            rec.paid_amount = sum(rec.transaction_ids.mapped('amount'))

    @api.depends('paid_amount', 'course_amount')
    def _compute_due_amount(self):
        for rec in self:
            rec.due_amount = rec.course_amount - rec.paid_amount

    # @api.model
    # def create(self,vals):
    #     name = vals.get('fullName')
    #     email = vals.get('email')
    #     if name and email:
    #         self.env['res.users'].sudo().create({
    #             'name': name,
    #             'login': email,
    #             'password': email,
    #         })