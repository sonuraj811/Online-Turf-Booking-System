from ast import mod
from django.db import models


# Create your models here.

class TurfDetails(models.Model):
    
     Turf_id = models.AutoField(primary_key=True)
     Turf_area = models.CharField(max_length=200)
     Turf_name =models.CharField(max_length=200)
     Turf_catogary = models.CharField(max_length=200)
     
class Booking_Confirmation(models.Model):
     
     booking_id = models.AutoField(primary_key= True)
     booking_date = models.DateField(auto_now_add=False)
     booking_time = models.CharField(max_length=200)
     Turf_id = models.CharField(max_length=200)
     Turf_name = models.CharField(max_length=200)
     Turf_area = models.CharField(max_length=200)
     Turf_catogary = models.CharField(max_length=200)
     customer_name = models.CharField(max_length=200)
     customer_phone = models.CharField(max_length=200)
     
     
     
    
