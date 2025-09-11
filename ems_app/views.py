from django.shortcuts import render,redirect, get_object_or_404
from .models import Employee, Department
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
# Create your views here. or controllers
def login_view(request):
    if request.user.is_authenticated:
        return redirect('employee_list')
    # handle form login submission
    if request.method == "POST":
        name = request.POST.get('username')
        password = request.POST.get('password')
    
        user = authenticate(request, username=name, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome Back, {user.name}!')
            next_url= request.GET.get('next') or request.POST.get('next') or 'employee_list'
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')
    return render(request, 'ems/login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Successfully logged out.')
    return redirect('login')

# CRUD Operations for Employee
@login_required
def employee_list(request):
    employees = Employee.objects.select_related('department').all()
    # prepare a context to pass into template
    context={
        'employees': employees,
        'user_role': request.user.role, #assuming role is a custom filed on User
        'total_employees': employees.count(),
    }
    # render list page
    return render(request, 'ems/employee_list.html', context)

@login_required
def emnployee_create(request):
    if request.method == "POST":
        try:
            # get selected department
            department = Department.objects.get(id=request.POST['department'])
            # create new employee
            Employee.objects.create(
                name= request.POST['name'],
                email= request.POST['email'],
                department= department,
                position= request.POST['position'],
                salary= request.POST['salary'],
            ) 
            messages.success(request, 'Employee created successfully.')
            return redirect('employee_list')
        except Department.DoesNotExist:
            messages.error(request, 'Selected department does not exist.')
        except Exception as e:
            messages.error(request, f'Error creating employee: {str(e)}')
        
    # if GET request or form submission failed
    departments = Department.objects.all()
    return render(request, 'ems/create.html', {'departments': departments})

@login_required
def employee_edit(request, pk):
    # get the employee object or return 404 if not found
    employee = get_object_or_404(Employee, pk=pk)
    # form submission
    if request.method == "POST":
        try:
            # update whole employee object fields
            employee.name = request.POST['name']
            employee.email = request.POST['email']
            employee.department = Department.objects.get(id=request.POST['department'])
            employee.position = request.POST['position']
            employee.salary = request.POST['salary']
            employee.save() 

            messages.success(request, 'Employee updated successfully.')
            return redirect('employee_list')
        
        except Department.DoesNotExist:
            messages.error(request, 'Selected department does not exist.')
        except Exception as e:
            messages.error(request, f'Error updating employee: {str(e)}')

    # if GET request or form submission failed
    departments = Department.objects.all()
    context={
        'employees': employee,
        'departments': departments,
    }
    return render(request, 'ems/edit.html', context)

@login_required
def employee_delete(request, pk):
    # get employee object or return 404 if not found
    employee = get_object_or_404(Employee, pk=pk)
    employee_name = employee.name
    employee.delete()

    messages.success(request, f'Employee {employee_name} deleted successfully.')
    return redirect('employee_list')

