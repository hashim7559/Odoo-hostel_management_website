# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
class Website(http.Controller):
    @http.route('/student_registration', type='http', auth='public', website=True)
    def student_registration(self, **kwargs):
        user_name = request.env.user.name if request.env.user.id else 'Guest'
        rooms = request.env['hostel.room'].search([('room_status','in',['empty','partial'])])
        print(123123123,user_name)

        return request.render('hostel_management_website.student_registration',{'user_name':user_name,
                                                                                'rooms':rooms,} )
    @http.route('/student_registration/submit', type='http', auth='public',website=True, methods=['POST'])
    def student_registration_submit(self, **post):
        print(123213213)
        print(post.get('rooms'))
        room= request.env['hostel.room'].search([('room_number','=',post.get('rooms'))])
        print(room)
        request.env['hostel.student'].sudo().create({
            'name':post.get('name'),
            'email':post.get('email'),
            'room_id':room.id,
        })
        return request.render('hostel_management_website.thankyou_pge')
