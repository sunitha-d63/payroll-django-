from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Employee, Attendance, Payroll
from .forms import EmployeeForm, AttendanceForm, PayrollForm
from .forms import UserCreationForm
from django.contrib.auth import login
from django.http import HttpResponse
from .models import Payroll
from django.template.loader import render_to_string
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Payroll

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'payroll/employee_list.html', {'employees': employees})

@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added successfully!')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'payroll/employee_form.html', {'form': form})

@login_required
def attendance_list(request):
    attendance = Attendance.objects.all()
    return render(request, 'payroll/attendance_form.html', {'attendance': attendance})

@login_required
def add_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Attendance recorded successfully!')
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'payroll/attendance_form.html', {'form': form})

@login_required
def payroll_list(request):
    payroll = Payroll.objects.all()
    return render(request, 'payroll/payroll_list.html', {'payroll': payroll})

@login_required
def add_payroll(request):
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payroll generated successfully!')
            return redirect('payroll_list')
    else:
        form = PayrollForm()
    return render(request, 'payroll/payroll_form.html', {'form': form})

def home(request):
    employees = Employee.objects.all()
    return render(request, 'payroll/home.html', {'employees': employees})

def dashboard(request):
    return render(request, 'payroll/dashboard.html')

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import SignupForm, LoginForm
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome {user.username}! Your account has been created.")
            return redirect('dashboard')
    else:
        form = SignupForm()
    return render(request, 'payroll/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

@login_required
def payroll_detail(request, pk):
    p = get_object_or_404(Payroll, pk=pk)
    return render(request, 'payroll/payroll_detail.html', {'payroll': p})

@login_required
def edit_payroll(request, pk):
    p = get_object_or_404(Payroll, pk=pk)
    if request.method == 'POST':
        form = PayrollForm(request.POST, instance=p)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payroll updated successfully!')
            return redirect('payroll_list')
    else:
        form = PayrollForm(instance=p)
    return render(request, 'payroll/payroll_form.html', {'form': form})

@login_required
def delete_payroll(request, pk):
    p = get_object_or_404(Payroll, pk=pk)
    p.delete()
    messages.success(request, 'Payroll deleted successfully!')
    return redirect('payroll_list')


@login_required
def payroll_pdf(request, pk):
    payroll = get_object_or_404(Payroll, id=pk)

    template_path = 'payroll/payroll_pdf.html'
    context = {'payroll': [payroll]}

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="payroll_{payroll.id}.pdf"'

    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF <pre>' + html + '</pre>')

    return response