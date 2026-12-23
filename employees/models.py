from django.db import models

class employees(models.Model):
    empNmae=models.CharField(max_length=55)
    email=models.CharField(max_length=100)
    department=models.CharField(max_length=50)
  

