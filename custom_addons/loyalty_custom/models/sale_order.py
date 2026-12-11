from odoo import models, fields
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    points_used = fields.Boolean(string='Points déjà utilisés', default=False, copy=False)

    def action_confirm(self):
        res = super().action_confirm()
        for order in self:
            earned_points = int(order.amount_total // 10)
            if earned_points > 0:
                self.env['loyalty.points'].create({
                    'partner_id': order.partner_id.id,
                    'order_id': order.id,
                    'points': earned_points,
                    'type': 'gain',
                })
        return res

    def action_cancel(self):
        res = super().action_cancel()
        for order in self:
            gained_records = self.env['loyalty.points'].search([
                ('order_id', '=', order.id),
                ('type', '=', 'gain'),
            ])
            gained_records.unlink()
        return res

    def action_use_loyalty_points(self):
        for order in self:
            if order.points_used:
                raise UserError("Vous avez déjà utilisé vos points sur cette commande.")
            available_points = order.partner_id.total_points
            if available_points <= 0:
                raise UserError("Ce client n'a aucun point de fidélité disponible.")

            points_to_use = min(available_points, int(order.amount_total))
            if points_to_use <= 0:
                raise UserError("Le montant de la commande est trop faible pour appliquer une réduction.")

            self.env['sale.order.line'].create({
                'order_id': order.id,
                'name': f'Réduction fidélité ({points_to_use} points)',
                'product_uom_qty': 1,
                'price_unit': -float(points_to_use),
            })

            self.env['loyalty.points'].create({
                'partner_id': order.partner_id.id,
                'order_id': order.id,
                'points': points_to_use,
                'type': 'utilisation',
            })
            order.points_used = True
