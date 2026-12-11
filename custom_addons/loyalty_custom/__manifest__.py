{
    'name': 'Fidélité Client Custom',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Gestion des points de fidélité sur les commandes',
    'depends': ['sale', 'website_sale'],
    'data': [],
    'installable': True,
    'application': True,
    'data': [
        'security/ir.model.access.csv',
        'views/loyalty_views.xml',
    ],
}