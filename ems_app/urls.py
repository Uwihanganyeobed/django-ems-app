from django.urls import path
from . import views

urlpatterns = [
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('',views.employee_list,name='employee_list'),
    path('create/',views.emnployee_create,name='employee_create'),
    path('edit/<int:pk>/',views.employee_edit,name='employee_edit'),
    path('delete/<int:pk>/',views.employee_delete,name='employee_delete'),
]