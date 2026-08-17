from pyexpat.errors import messages
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from booking.models import TurfDetails
from booking.froms import TurfDetailsForm


# Create your views here.
# index rendering....
def index(request):
    return render (request,'index.html')

def manager_home(request):
    return render(request,'turf_manager_home.html')

def booking(request):
    return render(request, 'booking.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def manage_turf(request):
    return render(request,'manage_turf.html')

def signin(request):
    
    if request.method == 'POST' :
        username = request.POST['username']
        password = request.POST['password']
        
        user1 = authenticate(request, username = username , password = password)
        
        if user1 is not None:
            request.session['username'] = username
            request.session['password'] = password
            login(request, user1)
            return redirect('manager_home')
    
    return render(request, 'login.html')

def signout(request):
    
    logout(request)
    return redirect('index')


# turf settings manager

def add_turf(request):
    
    if request.method == 'POST':
        
        turf_area = request.POST['area']
        turf_catogary = request.POST['catogary']
        turf_name = request.POST['turf_name']
        
        new_turf = TurfDetails.objects.create(Turf_area=turf_area,Turf_catogary=turf_catogary,Turf_name=turf_name)
        new_turf.save()
        messages.success(request,'New Turf Added to list')
        return redirect('manage_turf')

    return render(request,'add_turf.html')

def edit_turf(request):
    
    turf = TurfDetails.objects.all()
    if request.method=='POST':
        Turf_id = request.POST['submit']
        Turf_det = TurfDetails.objects.get(Turf_id = Turf_id)
        Turf_det.delete()
        messages.info(request,'Turf Deleted succesfully')
        return redirect('edit_turf')
    
    return render(request,'edit_turf.html',{'turf':turf})

