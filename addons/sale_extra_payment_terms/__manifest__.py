{
    'name': "Sale Extra Payment Terms",

    'summary': "Add extra payment terms field to sale orders",

    'description': """
Sale Extra Payment Terms
========================
This module adds an extra payment terms field to sale orders.
This allows you to have a secondary payment terms option in addition to the standard payment terms.
    """,

    'author': "Your Company",
    'website': "https://www.yourcompany.com",

    'category': 'Sales',
    'version': '1.0',

    # any module necessary for this one to work correctly
    'depends': ['sale', 'account'],

    # always loaded
    'data': [
        'views/sale_order_views.xml',
    ],
}

