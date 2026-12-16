# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class Website(http.Controller):
    @http.route('/student_registration', type='http', auth='public', website=True)
    def student_registration(self, **kwargs):
        rooms = request.env['hostel.room'].search([('room_status','in',['empty','partial'])])
        print(123123123)

        return request.render('hostel_management_website.student_registration',{
                                                                                'rooms':rooms,} )
    @http.route('/student_registration/submit', type='http', auth='public',website=True, methods=['POST'])
    def student_registration_submit(self, **post):
        print(123213213)
        print(post.get('rooms'))
        room= request.env['hostel.room'].browse(int(post.get('rooms')))
        print(room)
        print(room.facilities_id)
        request.env['hostel.student'].sudo().create({
            'name':post.get('name'),
            'email':post.get('email'),
            'room_id':room.id,
        })
        return request.render('hostel_management_website.thankyou_pge')

    @http.route('/student_registration/rpc', type='jsonrpc', auth='public', methods=['POST'])
    def rpc_call(self, name):
        print("hello")
        print(name)
        room = request.env['hostel.room'].search([('room_number','=',name)])
        # print(room)
        # print(room.facilities_id)

        return room.facilities_id

