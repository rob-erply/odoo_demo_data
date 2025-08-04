from odoo import models, fields, api

class Commission(models.Model):
    _name = 'commission.management'
    _description = 'Comisión de Agente Inmobiliario'

    name = fields.Char(string='Referencia')
    agent_id = fields.Many2one('res.partner', string='Agente', required=True)
    sale_order_id = fields.Many2one('sale.order', string='Orden de Venta')
    invoice_id = fields.Many2one('account.move', string='Factura')
    unit_id = fields.Many2one('product.product', string='Unidad Inmobiliaria')
    amount = fields.Float(string='Monto Comisión', required=True)
    date = fields.Date(string='Fecha', default=fields.Date.today)
    state = fields.Selection([
        ('pending', 'Pendiente'),
        ('paid', 'Pagada')
    ], string='Estado', default='pending')

    @api.model
    def create_commission(self, agent, sale_order, invoice, unit, amount):
        return self.create({
            'agent_id': agent.id,
            'sale_order_id': sale_order.id,
            'invoice_id': invoice.id,
            'unit_id': unit.id,
            'amount': amount,
        })
