from odoo import models, fields, api

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    newsletter_mailing_list_id1 = fields.Many2one(
        'mailing.list',
        string="IT Infrastructure",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id1'
    )

    newsletter_mailing_list_id2 = fields.Many2one(
        'mailing.list',
        string="ERP",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id2'
    )

    newsletter_mailing_list_id3 = fields.Many2one(
        'mailing.list',
        string="AI",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id3'
    )

    newsletter_mailing_list_id4 = fields.Many2one(
        'mailing.list',
        string="Websites &amp; E-Commerce",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id4'
    )

    newsletter_mailing_list_id5 = fields.Many2one(
        'mailing.list',
        string="Business &amp; Change Management",
        config_parameter='infs_ecommerce.newsletter_mailing_list_id5'
    )
