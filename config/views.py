from django.shortcuts import render, get_object_or_404
from employees.models import employees

def getEmpData(request):
    emp_data = employees.objects.all()
    return render(request, 'home.html', {'employees': emp_data})


def getEmployee(request, id):
    emp = get_object_or_404(employees, id=id)
    return render(request, 'employee_details.html', {'emp': emp})