from odoo import models, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    @api.model
    def create(self, vals):
        invoice = super().create(vals)
        # Solo para facturas de venta
        if invoice.move_type == 'out_invoice' and invoice.sale_order_ids:
            for sale_order in invoice.sale_order_ids:
                # Buscar agente y unidad asociada
                agent = sale_order.agent_id if hasattr(sale_order, 'agent_id') else None
                unit = sale_order.order_line[0].product_id if sale_order.order_line else None
                # Calcular comisión (ejemplo: 3% inicial, 1% cuota)
                amount = invoice.amount_total * 0.01
                if agent and unit:
                    invoice.env['commission.management'].create({
                        'name': f'Comisión {invoice.name}',
                        'agent_id': agent.id,
                        'sale_order_id': sale_order.id,
                        'invoice_id': invoice.id,
                        'unit_id': unit.id,
                        'amount': amount,
                    })
        return invoice
