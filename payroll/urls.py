from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.add_employee, name='add_employee'),
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.add_attendance, name='add_attendance'),
    path('payroll/<int:pk>/', views.payroll_detail, name='payroll_detail'),
    path('payroll/<int:pk>/edit/', views.edit_payroll, name='payroll_edit'),
    path('payroll/<int:pk>/delete/', views.delete_payroll, name='payroll_delete'),
    path('payroll/<int:pk>/pdf/', views.payroll_pdf, name='payroll_pdf'),
    path('payroll/', views.payroll_list, name='payroll_list'),
    path('payroll/add/', views.add_payroll, name='add_payroll'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
