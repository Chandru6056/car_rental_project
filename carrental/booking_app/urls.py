from django.urls import path
from . import views

urlpatterns=[
    path('',views.index,name='index'),
    path('home/',views.home,name='home'),
    path('contact/',views.contact,name='contact'),
    path('about/',views.about,name='about'),
    path('car_details<int:pk>/',views.car_details,name='car_details'),
    path('book_car/<int:pk>/',views.book_car,name='book_car'),
    path('admin-bookings/', views.admin_booking, name='admin_bookings'),
    path('profile/',views.profile,name='profile'),
    path('cancel_booking/<int:pk>/',views.cancel_booking,name='cancel_booking'),
    path('login/',views.login_view,name='login'),
    path('signup/',views.signup_view,name='signup'),
    path('logout/',views.logout_view,name='logout'),
    path('add_review/<int:pk>/', views.add_review, name='add_review'),
]