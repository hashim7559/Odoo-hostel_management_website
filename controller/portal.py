# -*- coding: utf-8 -*-
from odoo import http , _
from odoo.http import request
class PortalLeaveRequest(http.Controller):
    '''
    this class discribes  fuction to specify controller
    '''
    @http.route('/my/leaves', type='http', auth='public',website=True)
    def my(self,  filterby=None, sortby=None):
        '''
        this fuction discribes to contorller when trigger based on webpage is
        redirected to 'my/leaves' page.
        parameters:
            filterby: filter by leave_request
            sortby: sort by leave_request
        '''
        domain = [('student_id.partner_id', '=', request.env.user.partner_id.id)]
        searchbar_filters = {
            'all': {'label':'All','domain': []},
            'new': {'label': _('New'), 'domain': [('status', '=', 'new')]},
            'approved':{'label': _('Approved'),'domain':[('status', '=', 'approved')]},
            'rejected':{'label': _('Rejected'),'domain':[('status', '=', 'rejected')]},

        }
        searchbar_sortings = {
            'from_date': {'label': _('From Date'), 'order': 'from_date desc'},
            'to_date': {'label': _('To Date'), 'order': 'to_date desc'},
        }
        if not sortby:
            sortby = 'from_date'
        order =searchbar_sortings[sortby]['order']
        if not filterby:
            filterby = 'all'
        domain += searchbar_filters[filterby]['domain']

        leaves = request.env['leave.request'].sudo().search([])
        filtered_leaves = leaves.search(domain,order=order)
        return request.render('hostel_management_website.portal_my_leave_request',
                              {
                                  'leaves':filtered_leaves,
                                  'page_name':'leave_requests',
                                  'default_url':'/my/leaves',
                                  'searchbar_sortings': searchbar_sortings,
                                  'sortby':sortby,
                                  'searchbar_filters': searchbar_filters,
                                  'filterby':filterby,
                              })
