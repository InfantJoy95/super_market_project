from odoo import fields, models, api


class TestingDataLoad(models.Model):
    _name = "test.some"
    _description = "testuing"

    name = fields.Char("Full Name")
    job = fields.Char("Job",default="Delivery Boy")
    salary = fields.Integer(string="Salary")
    bloodgroup_id = fields.Many2one('blood.group', string="Blood Group")

    @api.model_create_multi
    def create(self, vals):
        rtn = super(TestingDataLoad, self).create(vals)
        # print(f"return the variable value{rtn} and value that hold in vals {vals}")
        return rtn

    def write(self, vals):
        print("Value \n", vals)
        rtn = super(TestingDataLoad, self).write(vals)
        print("return value is : ", rtn)
        return rtn

    def clickme(self):
        self.job = "machanic"
        bloodgroup_id = 4
        data = super(TestingDataLoad, self).browse(1)
        print(data)

    def copy(self, default=None):
        # print(f"self : -> {self} \n vals : -> vals")
        rtn = super(TestingDataLoad, self).copy(default=default)
        print(rtn)
        return rtn
    @api.model
    def default_get(self,field_list=[]):
        rtn = super(TestingDataLoad,self).default_get(field_list)
        rtn['name']= "Ghost Rider"
        print(rtn)
        return rtn

    def fun_search(self):
        # rtn = self.env['test.some'].browse([1,2,3,4])
        record_list = self.env['test.some'].search([])
        # rtn = record_list.filtered(lambda x: x.salary > 1000)
        rtn = record_list.mapped(lambda x:x.bloodgroup_id)
        for i in rtn:
            print(i.blood_group_name)
        print(rtn)
        print(rtn.sorted(key='id'))
