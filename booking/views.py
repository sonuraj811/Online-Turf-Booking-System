from django.shortcuts import render,redirect
from django.contrib import messages
from django.http import HttpResponse

from .models import TurfDetails, Booking_Confirmation


# Create your views here.
def turf_details(request):
    
    turf_area = request.POST['area']
    turf_catogary = request.POST['catogary']
    
    items = TurfDetails.objects.filter(Turf_area= turf_area,Turf_catogary = turf_catogary)
    if items is not None:
        return render (request,'turf_list.html',{'items':items})
    else:
        messages.info(request,'Turf Not Found')
        return redirect('booking')
    
def book_slot(request):
    
    turf_id = request.POST['submit']
    Turf = TurfDetails.objects.filter(Turf_id = turf_id)
            
    return render(request,'book_slot.html',{'turf':Turf})

def book_confirm(request):
    
    if request.method == 'POST':
        
        turf_id = request.POST['submit']
        Turf_name = request.POST['turf_name']
        turf_area = request.POST['turf_area']
        turf_catogary = request.POST['turf_catogary']
        book_date = request.POST['date']
        book_slot = request.POST['time']
        customer_name = request.POST['customer_name']
        customer_mobile = request.POST['customer_mobile']
        
        if Booking_Confirmation.objects.filter(booking_date = book_date ,booking_time = book_slot,Turf_id = turf_id).exists():
                messages.info(request,"Selected Slot is Not Avileable Please Select Another slot")
                return redirect('index')
        else:
            confirmation = Booking_Confirmation.objects.create(booking_date = book_date ,booking_time = book_slot,Turf_id = turf_id ,Turf_name = Turf_name ,Turf_area = turf_area,Turf_catogary = turf_catogary,customer_name = customer_name,customer_phone = customer_mobile)
            confirmation.save()
            return render(request,'booking_confirm.html')
        
def manage_booking(request):
    
    if request.method=='POST':
        booking_id = request.POST['submit']
        booking = Booking_Confirmation.objects.get(booking_id = booking_id)
        booking.delete()
        messages.info(request,'Booking was cancelled succesfully')
        return redirect('manage_booking')
    
    bookings = Booking_Confirmation.objects.all()
    return render(request,'manage_booking.html',{'bookings':bookings})


    
    
        
        
        
    
    