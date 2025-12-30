{
    'name': 'Odoom 2',
    'version': '17.0.0.1.0',
    'category': 'Extra Tools',
    'depends': ['web'],
    'author': 'Pitiyanky',
    'data': [
        'views/views.xml',
        'views/templates.xml'
    ],
     'assets': {
        'web.assets_backend': [
            'odoom/static/src/js/doom_action.js',
            'odoom/static/src/xml/doom_action.xml',
        ],
    },
    'installable': True,
    'application': True,
}