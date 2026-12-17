# -*- coding: utf-8 -*-
from odoo import http ,_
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
        rooms = request.env['hostel.room'].search([('room_status', 'in', ['empty', 'partial'])])
        student_emails = request.env['res.partner'].search([('email', '=', post.get('email'))])
        name=post.get('name')

        email = post.get('email')
        old_room = post.get('room')
        print("roooooom",old_room)

        print(student_emails)
        if student_emails:
            error = _("Email id Already registered.")
            print(error)
            return request.render('hostel_management_website.student_registration',
                                  {'rooms':rooms,'error':error,'old_name':name,'email':email,'old_room':old_room})
        else:
            room = request.env['hostel.room'].browse(int(post.get('room')))
            print(room)
            print(room.facilities_id)
            request.env['hostel.student'].sudo().create({
                'name': post.get('name'),
                'email': post.get('email'),
                'room_id': room.id,
            })
            return request.render('hostel_management_website.thankyou_pge')




    @http.route('/student_registration/rpc', type='jsonrpc', auth='public', methods=['POST'])
    def rpc_call(self, name):
        print("hello")
        print(name,"ds")
        room = request.env['hostel.room'].browse(int(name))
        print(room)
        print(room.facilities_id)
        facilities = room.facilities_id.mapped('facility_name')
        print(facilities)

        return {"facilities":facilities,"rent":room.total_rent}

    @http.route('/student_registration/email/rpc', type='jsonrpc', auth='public', methods=['POST'])
    def rpc_call_email(self, email):
        print("hello")
        email = email.rstrip()
        student_emails = request.env['res.partner'].search([('email','=',email)])
        print(student_emails)
        if student_emails:
            result = True
        else:
            result = False
        return result