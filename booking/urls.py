from django.urls import path
from.import views

urlpatterns = [
    path('turf_details',views.turf_details,name='turf_details'),
    path('book_slot',views.book_slot,name='book_slot'),
    path('book_confirm',views.book_confirm,name = 'book_confirm'),
    path('manage_booking',views.manage_booking,name= 'manage_booking'),
]
