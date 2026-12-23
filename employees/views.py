from django.shortcuts import render
from employees.models import employees
from django.http import HttpResponse

# Create your views here.
def getEmpdetails(request,pk):
    Empdetails=employees.object.filter(pk=pk)
    print(Empdetails)
    return HttpResponse(Empdetails)