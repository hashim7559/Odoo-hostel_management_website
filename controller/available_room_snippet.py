# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
class AvailableRoomSnippets(http.Controller):
    @http.route('/get_available_room', type='jsonrpc', auth='public', website=True)
    def available_room_snippets(self):
        rooms=request.env['hostel.room'].sudo().search_read(
            [('room_status','in',['empty','partial'])],
            fields=['room_number','room_type','total_rent'],limit=8)
        values ={
            'rooms':rooms,
        }
        return values

    @http.route('/available_room/<int:room_id>',type='http',auth='public', website=True)
    def available_room_detail(self, room_id):
        print(room_id)
        room= request.env['hostel.room'].sudo().browse(room_id)
        print(room)
        return request.render('hostel_management_website.available_room',{'room_number':room.room_number})