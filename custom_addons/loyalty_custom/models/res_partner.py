from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    loyalty_point_ids = fields.One2many('loyalty.points', 'partner_id', string='Historique des points')
    total_points = fields.Integer(string='Total points', compute='_compute_total_points', store=True)

    @api.depends('loyalty_point_ids.points', 'loyalty_point_ids.type')
    def _compute_total_points(self):
        for partner in self:
            total = 0
            for line in partner.loyalty_point_ids:
                if line.type == 'gain':
                    total += line.points
                elif line.type == 'utilisation':
                    total -= line.points
            partner.total_points = total
