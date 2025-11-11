from odoo import models, fields, api

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    newsletter_mailing_list_id = fields.Many2one(
        'mailing.list',
        string="Contact List for Newsletter",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id'
    )
