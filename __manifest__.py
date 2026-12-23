# -*- coding: utf-8 -*-

{
    'name': 'Hostel Management Website',
    'version': '20.0.0.0.0',
    'application': True,
    'sequence': 1,
    'depends': ['hostel_management'],
    'data': [
        'views/templates.xml',
        'views/snippets/available_room_template.xml',
        'data/portal_entry_data.xml',
        'views/leave_request_portal_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'hostel_management_website/static/src/js/website.js',
            'hostel_management_website/static/src/xml/available_room_content.xml',
            'hostel_management_website/static/src/js/product_category.js',

        ],
    }
}
