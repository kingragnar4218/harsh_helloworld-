{
    'name': 'hello',
    'version': '19.0.1.0.1',
    'category': 'web',

    'summary': 'Complete management: patients, doctors, appointments, nurses — all in Odoo',

    'author': 'Harsh Tankariya',
    'website': 'https://www.itsedgar.tech/',
    'support': 'info.edgarteam@gmail.com',

    # Paid / Proprietary module
    'license': 'OPL-1',
    'price': 49.00,
    'currency': 'USD',

    'depends': [
        'mail',
    ],

    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],

    'demo': [
        'demo/demo.xml',
    ],

    'images': [
        'static/description/banner.png',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}



# {
#     'name': 'hello ',
#     'version': '19.0.1.0.0',
#     'category': 'web',
#     'summary': 'Complete  management: patients, doctors, appointments, nurses — all in Odoo',
#     'author': 'Harsh Tankariya',
#     'website': 'https://www.itsedgar.tech/',
#     'support': 'info.edgarteam@gmail.com',
#     'license': 'LGPL-3',
#         'depends': ['mail'],
#     'data': [
#         'security/security.xml',
#         'security/ir.model.access.csv',
#         'views/views.xml',
#         'views/templates.xml',
#     ],
#     # only loaded in demonstration mode
#     'demo': [
#         'demo/demo.xml',
#     ],
#     'images': ['static/description/banner.png'],
#     'installable': True,
#     'application': True,
#     'auto_install': False,
# }















# # -*- coding: utf-8 -*-
# {
#     'name': "Hello World",

#     'summary': """
#         Hello World module
#     """,

#     'description': """
        
#     """,
#     'license': 'GPL-3',
#     'author': "abc",
#     'website': "https://abc.com",

#     # Categories can be used to filter modules in modules listing
#     # Check https://github.com/odoo/odoo/blob/16.0/odoo/addons/base/data/ir_module_category_data.xml
#     # for the full list
#     'category': 'Custom',
#     'version': '0.1',

#     # any module necessary for this one to work correctly
#     'depends': ['base'],

#     # always loaded
#     'data': [
#         'security/security.xml',
#         'security/ir.model.access.csv',
#         'views/views.xml',
#         'views/templates.xml',
#     ],
#     # only loaded in demonstration mode
#     'demo': [
#         'demo/demo.xml',
#     ],
#     'installable': True,
#     'application': True,
# }
