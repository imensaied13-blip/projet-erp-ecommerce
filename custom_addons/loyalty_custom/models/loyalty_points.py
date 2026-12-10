from odoo import models, fields

class LoyaltyPoints(models.Model):
    _name = 'loyalty.points'
    _description = 'Historique des points de fidélité'
    _order = 'date desc'

    partner_id = fields.Many2one('res.partner', string='Client', required=True, ondelete='cascade')
    order_id = fields.Many2one('sale.order', string='Commande', ondelete='set null')
    points = fields.Integer(string='Points', required=True)
    date = fields.Datetime(string='Date', default=fields.Datetime.now, required=True)
    type = fields.Selection([
        ('gain', 'Gain'),
        ('utilisation', 'Utilisation'),
    ], string='Type', required=True)
