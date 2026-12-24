# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
class AvailableRoomSnippets(http.Controller):
    '''
    used to add snippet in website through controller.
    '''
    @http.route('/get_available_room', type='jsonrpc', auth='public', website=True)
    def available_room_snippets(self):
        '''
        this function is used to get available rooms in snippets find all rooms
        are in available and list all their images in snippet format
        '''
        rooms=request.env['hostel.room'].sudo().search_read(
            [('room_status','in',['empty','partial'])],
            fields=['room_number','room_type','total_rent'],limit=8)
        demo = rooms

        for i,room in enumerate(rooms,start=0):
            file = request.env['ir.attachment'].sudo().search(
                [('res_model', '=', 'hostel.room'),
                 ('res_id', '=', room['id']), ],order='id', limit=1)
            demo[i]['file'] = file.id
        print(12212121,demo)
        print(12212121,demo[0]['file']  )
        values ={
            'rooms':demo,
        }
        return values

    @http.route('/available_room/<int:room_id>',type='http',auth='public', website=True)
    def available_room_detail(self, room_id):
        '''
        this function is used to get details of room trigger when room is clicked
        is based on the room number
        param:
        room_id
        '''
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



    @http.route('/student_registration/room_selected/<int:room_id>',type='http',auth='public', website=True)
    def student_registration_room_selected(self,room_id):
        '''
        This function is used to go back to student registration with selected
        room trigger when room is clicked
        is based on the room number
        param:
        room_id
        '''
        print(6545634563454,room_id)
        rooms = request.env['hostel.room'].search(
            [('room_status', 'in', ['empty', 'partial'])])
        return request.render('hostel_management_website.student_registration',
                              {'rooms': rooms, 'old_room': room_id, })
