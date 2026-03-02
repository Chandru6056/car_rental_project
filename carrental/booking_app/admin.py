from django.contrib import admin
from .models import Car,Booking,Category,Review
# Register your models here.
admin.site.register(Category)
admin.site.register(Car)
admin.site.register(Booking)
admin.site.register(Review)