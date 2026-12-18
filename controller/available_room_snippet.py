# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class AvailableRoomSnippet(http.Controller):
    @http.route('/available_room_snippet', type='json', auth="public",website=True)
    def available_room_snippet(self):
        rooms = request.env['hostel.room'].sudo().search([('room_status','in',['empty','partial'])])
        values={
            'rooms':rooms,
        }
        return values