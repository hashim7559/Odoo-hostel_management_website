
{
    'name': 'Hostel Management Website',
    'version': '20.0.0.0.0',
    'application': True,
    'sequence': 1,
    'depends': ['website','hostel_management'],
    'data': [
        # 'security/ir.access.csv',
        'views/templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'hostel_management_website/static/src/js/website.js',

        ],
    }
}