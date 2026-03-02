from django.db import models
from django.contrib.auth.models import User
# Create your models here.
from datetime import datetime
from django.core.exceptions import ValidationError
from decimal import Decimal
class Category(models.Model):
    category=(
        ('suv','SUV'),
        ('Crossover','CROSSOVER'),
        ('Sedan','SEDAN'),
        ("Sports Car",'SPORTS CAR'),
        ("Coupe",'COUPE'),
        ("Minivan",'MINIVAN')
    )
    car_type=models.CharField(max_length=50,choices=category)

    def __str__(self):
        return self.car_type
    
class Car(models.Model):
    car_name=models.CharField(max_length=100)
    model_name=models.CharField(max_length=100)
    car_image=models.ImageField(upload_to='images/')
    rent=models.DecimalField(max_digits=10,decimal_places=2)
    year=models.PositiveIntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    created=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.car_name} ({self.model_name})"
    
class Booking(models.Model):
    STATUS_CHOICES = (
        ('Booked', 'Booked'),
        ('Cancelled', 'Cancelled'),
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    car=models.ForeignKey(Car,on_delete=models.CASCADE)
    hours = models.PositiveIntegerField(default=1,blank=True,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
    start_date=models.DateField(blank=True,null=True)
    end_date=models.DateField(blank=True,null=True)
    start_time=models.TimeField(blank=True,null=True)
    end_time=models.TimeField(blank=True,null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Booked',blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} booked {self.car.car_name}"
    def clean(self):
        if self.start_date > self.end_date:
            raise ValidationError("End date must be after start date")

        if self.start_date == self.end_date and self.start_time >= self.end_time:
            raise ValidationError("End time must be after start time")
    def save(self, *args, **kwargs):

        start = datetime.combine(self.start_date, self.start_time)
        end = datetime.combine(self.end_date, self.end_time)

        duration_hours = Decimal((end - start).total_seconds()) / Decimal(3600)

        if duration_hours > 0:
            self.price = duration_hours * self.car.rent

        super().save(*args, **kwargs)

        


class Review(models.Model):
    car=models.ForeignKey(Car,on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating=models.PositiveBigIntegerField(default=1)
    description=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return f"{self.car.car_name}'rating"