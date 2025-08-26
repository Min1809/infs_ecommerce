# -*- coding: utf-8 -*-
{
    'name': "infs_ecommerce",
    'version': '1.0.0',
    'category': 'infs',
    'author': "INFS - Min Pyae Sone",
    'summary': 'INFS Module for E-commerce Customization',
    'description': """
        INFS module for E-commerce Customization.
    """,
    'depends': ['base', 'web', 'mail','mass_mailing','website','website_sale'],
    'data': [
        'views/res_config_settings_view.xml',
    ],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
    'application': True,
    'sequence': -100,
}

