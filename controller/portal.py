# -*- coding: utf-8 -*-
from odoo import http , _
from odoo.http import request
class PortalLeaveRequest(http.Controller):
    @http.route('/my/leaves', type='http', auth='public',website=True)
    def my(self, page=1, date_begin=None, date_end=None, sortby=None, filterby=None, **kw):
        values = self._prepare_my_leave_request_values(page,date_begin,date_end,sortby,filterby)
        print(87877878,values)
        print(98765,"redicted to contact us")
        leaves = request.env['leave.request'].sudo().search([('student_id.partner_id', '=', request.env.user.partner_id.id)])
        print(request.env.user.partner_id.id)
        print(leaves)
        for leave in leaves:
            print("id",leave.id)
            print("from_date",leave.from_date)
            print("to_date",leave.to_date)
            print("status",leave.status)
            print("leave_type",leave.leave_type)


        return request.render('hostel_management_website.portal_my_leave_request',{'leaves':leaves})

    def _prepare_my_leave_request_values(self,page,date_begin,date_end,sortby,filterby, domain=None):
        # values= self._prepare_portal_layout_values()
        # print(34545345345,values)
        values = {}

        searchbar_sortings = self._get_leave_searchbar_sortings()
        if not sortby:
            sortby = 'from_date'
        order = searchbar_sortings[sortby]['order']
        print("order",order)

        searchbar_filters = self._get_leave_searchbar_filters()
        if not filterby:
            filterby = 'all_type'
        domain = searchbar_filters[filterby]['domain']
        print("domain", domain)

        values.update({
            'searchbar_sortings':searchbar_sortings,
            'sortby':sortby,
            'searchbar_filters':searchbar_filters,
            'filterby':filterby,
        })
        return values

    def _get_leave_searchbar_sortings(self):
        return {
            'from_date':{'label':_('From date'),'order':'from_date desc'},
            'to_date':{'label':_('To date'),'order':'to_date desc'},
            'status':{'label':_('Status'),'order':'status desc'},
            'leave_type':{'label':_('Leave Type'),'order':'leave_type desc'},
        }
    def _get_leave_searchbar_filters(self):
        return {
            'all_type':{'label': _('All'),'domain':[]},
            'new':{'label': _('New'),'domain':[('status', '=', 'new')]},
            'approved':{'label': _('Approved'),'domain':[('status', '=', 'approved')]},
            'rejected':{'label': _('Rejected'),'domain':[('status', '=', 'rejected')]},
        }