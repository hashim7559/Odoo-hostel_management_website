# -*- coding: utf-8 -*-
from odoo import http ,_
from odoo.http import request

class Website(http.Controller):
    '''this class ciscribes the website controller'''

    @http.route('/student_registration', type='http', auth='public', website=True)
    def student_registration(self, **kwargs):
        '''
        this method is used to triger based on route if url set to
        /student_registration this method will trigger.
        '''
        rooms = request.env['hostel.room'].search([('room_status','in',['empty','partial'])])
        old_room = 0
        return request.render('hostel_management_website.student_registration',
                              {'rooms':rooms,'old_room':old_room,} )

    @http.route('/student_registration/submit', type='http', auth='public',website=True, methods=['POST'])
    def student_registration_submit(self, **post):
        '''
        this method is used to triger based on route if url set to
        /student_registration/submit this method will trigger.
        '''
        rooms = request.env['hostel.room'].search([
            ('room_status', 'in', ['empty', 'partial'])])
        student_emails = request.env['res.partner'].sudo().search([
            ('email', '=', post.get('email'))])
        name=post.get('name')
        email = post.get('email')
        old_room = post.get('room')
        if student_emails:
            error = _("Email id Already registered.")
            print(error)
            return request.render('hostel_management_website.student_registration',
                                  {'rooms':rooms,'error':error,'old_name':name,'email':email,'old_room':old_room})
        else:
            room = request.env['hostel.room'].browse(int(post.get('room')))
            student = request.env['hostel.student'].sudo().create({
                'name': post.get('name'),
                'email': post.get('email'),
                'room_id': room.id,
            })
            return request.render('hostel_management_website.thankyou_pge',{'student':student})




    @http.route('/student_registration/rpc', type='jsonrpc', auth='public', methods=['POST'])
    def rpc_call(self, name):
        '''
        this method is used to triger based on route if url set to
        /student_registration/rpc this method will trigger.
        rpc call.
        '''
        room = request.env['hostel.room'].browse(int(name)).sudo()
        facilities = room.facilities_id.mapped('facility_name')

        return {"facilities":facilities,"rent":room.total_rent}
