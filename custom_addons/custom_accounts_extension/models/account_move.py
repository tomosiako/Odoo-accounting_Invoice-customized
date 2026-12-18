# importing the required dependencies
from odoo import api, fields, models


# inheriting the accounting module so as we can modify it
class AccountMove(models.Model):
    _inherit = 'account.move'

    # declaring the new variables
    previous_reading = fields.Float(string="Previous")
    new_reading = fields.Float(string="New")
    actual_reading = fields.Float(compute='_compute_actual',string="Actual")
    quantity_reading= fields.Float(compute='_compute_actual',string="Quantity")

    # a function for the fields that are computed
    @api.depends()
    def _compute_actual(self):
        for rec in self:
            print(rec.new_reading)
            rec.actual_reading = 0
            rec.quantity_reading = 0
            rec.actual_reading = rec.new_reading - rec.previous_reading
            rec.quantity_reading = rec.actual_reading