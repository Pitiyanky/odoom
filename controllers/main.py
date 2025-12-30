# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class OdoomController(http.Controller):
    
    @http.route('/odoom/world', type='http', auth='user', website=False)
    def play_doom(self):
        # CSP relajado SOLO para esta página. Permite cargar WASM y scripts inline.
        headers = [
            ('Content-Security-Policy', "default-src 'self' data: blob:; script-src 'self' 'unsafe-eval' 'unsafe-inline'; style-src 'self' 'unsafe-inline';")
        ]
        return request.render('odoom.doom_standalone_page', {}, headers=headers)