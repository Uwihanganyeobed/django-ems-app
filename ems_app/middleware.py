from django.shortcuts import redirect
from django.urls import reverse

class RoleRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
   #check if user is try to access admin dashboard
    def __call__(self, request):
        if request.path.startswith('/admin-dashboard/') and request.user.is_authenticated:
            if request.user.role != 'ADMIN':
                return redirect('employee_list')
        response = self.get_response(request)
        return response