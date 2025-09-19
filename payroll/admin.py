from django.contrib import admin
from .models import User, Employee, Attendance, Payroll

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active')
    search_fields = ('username', 'email')
    ordering = ('-date_joined',)

class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 0
    fields = ('date', 'status')
    readonly_fields = ('date',)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'designation', 'department', 'basic_salary', 'date_of_joining')
    list_filter = ('designation', 'department')
    search_fields = ('user__username', 'designation', 'department')
    inlines = [AttendanceInline]

    def get_username(self, obj):
        return obj.user.username
    get_username.short_description = 'Username'
    get_username.admin_order_field = 'user__username'

@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'month', 'total_days', 'present_days', 'absent_days', 'gross_salary', 'deductions', 'net_salary')
    list_filter = ('month',)
    search_fields = ('employee__user__username',)

    def get_username(self, obj):
        return obj.employee.user.username
    get_username.short_description = 'Employee'
