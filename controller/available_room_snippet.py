# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
class AvailableRoomSnippets(http.Controller):
    @http.route('/get_available_room', type='jsonrpc', auth='public', website=True)
    def available_room_snippets(self):
        rooms=request.env['hostel.room'].sudo().search_read(
            [('room_status','in',['empty','partial'])],
            fields=['room_number','room_type','total_rent'],limit=8)
        demo = rooms

        for i,room in enumerate(rooms,start=0):
            file = request.env['ir.attachment'].sudo().search(
                [('res_model', '=', 'hostel.room'),
                 ('res_id', '=', room['id']), ], limit=1)
            demo[i]['file'] = file
        print(12212121,demo)
        print(12212121,demo[0]['file']  )
        values ={
            'rooms':demo,
        }
        # child_dict = {}
        # for room in rooms:
        #     file = request.env['ir.attachment'].sudo().search(
        #         [('res_model', '=', 'hostel.room'),
        #          ('res_id', '=', room['id']),],limit=1)
        #     child_dict[room['id']] = file
        #
        # values['file'] = child_dict
        return values

    @http.route('/available_room/<int:room_id>',type='http',auth='public', website=True)
    def available_room_detail(self, room_id):
        print(room_id)
        room= request.env['hostel.room'].sudo().search_read(
            [('id','=',room_id)],
            fields=['room_number','room_type','total_rent','room_type','room_status'],
        )
        print(room)
        print(room[0]['room_number'])
        file= request.env['ir.attachment'].sudo().search([('res_model', '=', 'hostel.room'),
                                                          ('res_id','=', room_id),])
        return request.render('hostel_management_website.available_room',{'room':room,'files':file})