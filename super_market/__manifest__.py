{
    'name': 'SuperMarket',
    'version': '1.0',
    'summary': 'Supermarket Maintance',
    'sequence': 10,
    'description': """
    SuperMarket maintainance software developing
    """,
    'category': 'Accounting/Accounting',
    'website': '#',
    'depends': [],
    'data': [
        'security/ir.model.access.csv',
        'data/products_available_template.xml',
        'data/blood_group_data.xml',
        'data/cron.xml',
        'data/test_data.xml',
        'data/ir_sequence.xml',
        'views/employee_view.xml',
        'views/super_market_view.xml',
        'views/blood_group_view.xml',
        'views/test_some_view.xml',
        'views/product_view.xml',
        'views/cart_view.xml',
        'views/customer_view.xml',

    ],
    'demo': [
    ],
    'installable': True,
    'application': True,
    'assets': {

    },
    'license': 'LGPL-3',
}
