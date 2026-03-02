from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login,logout
from . forms import SignupForm
from . utils import owner_required
from django.contrib.auth.decorators import login_required
from . models import Car,Booking,Review
from django.db.models import Q
from django.contrib.admin.views.decorators import staff_member_required
from datetime import datetime
from django.contrib import messages
# Create your views here.

def index(request):
    return render(request,'booking/index.html')

@staff_member_required
def admin_booking(request):
    bookings=Booking.objects.all().order_by('-created_at')
    return render(request,'booking/admin_bookings.html',{'bookings':bookings})


def home(request):
    query=request.GET.get('q','')
    
    if query:
        result=Car.objects.filter(Q(car_name__icontains=query)| Q(model_name__icontains=query))
    else:
        result=Car.objects.all()
    
    context={
        'query':query,
        'result':result
    }
    return render(request,'booking/home.html',context)

def contact(request):
    return render(request,'booking/contact.html')

def car_details(request,pk):
    car=get_object_or_404(Car,pk=pk)
    reviews = Review.objects.filter(car=car).order_by('-created_at')
    return render(request,'booking/car_details.html',{'car':car,'rating':reviews})
def about(request):
    return render(request,'booking/about.html')
def login_view(request):
    error=None
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        if not username or not password:
            error='enter username or password'
        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            if user.is_staff:
                return redirect('admin_bookings')
            return redirect('index')
        error="invalid credentials"
    return render(request,'auth/login.html',{'error':error})
# if user.groups.filter(name='CarOwner').exists():
#     return redirect('owner_dashboard')
# else:
#     return redirect('home')

def signup_view(request):
    error = None
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            # Owner checkbox
            if form.cleaned_data.get('is_owner'):
                user.is_staff = True
                user.save()
                # Optional: add to 'CarOwner' group
                group,create = Group.objects.get_or_create(name='CarOwner')
                user.groups.add(group)
            
            
            login(request, user)
            return redirect('home')
        else:
            error = "Please fix the errors below"
    else:
        form = SignupForm()

    return render(request, 'auth/signup.html', {'form': form, 'error': error})


@login_required
def book_car(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')

        # Convert to proper format
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
        start_time = datetime.strptime(start_time, "%H:%M").time()
        end_time = datetime.strptime(end_time, "%H:%M").time()

        # Validate
        if start_date > end_date:
            messages.error(request, "End date must be after start date")
            return redirect('car_details', pk=pk)

        if start_date == end_date and start_time >= end_time:
            messages.error(request, "End time must be after start time")
            return redirect('car_details', pk=pk)

        booking = Booking.objects.create(
            user=request.user,
            car=car,
            start_date=start_date,
            end_date=end_date,
            start_time=start_time,
            end_time=end_time
        )

        messages.success(request, "Car booked successfully!")
        return render(request,'booking/book.html',{'car':car,'booking':booking})   # or booking success page

    return render(request, 'booking/car_details.html', {'car': car})


@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, id=pk, user=request.user)

    if booking.status != "Cancelled":
        booking.status = "Cancelled"
        booking.save()

    return redirect('home')



@login_required
def add_review(request, pk):
    car = get_object_or_404(Car, pk=pk)

    # Check if user already reviewed
    existing_review = Review.objects.filter(car=car, user=request.user).first()

    if request.method == "POST":
        rating = int(request.POST.get("rating"))
        description = request.POST.get("description")

        if existing_review:
            messages.error(request, "You already reviewed this car.")
            return redirect("car_details", pk=pk)

        Review.objects.create(
            car=car,
            user=request.user,
            rating=rating,
            description=description
        )

        messages.success(request, "Review added successfully!")
        return redirect("car_details", pk=pk)

    # GET request → show review form
    return render(request, "booking/feedback.html", {
        "car": car,
        "existing_review": existing_review
    })


@login_required
def profile(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'booking/profile.html', {
        'bookings': bookings
    })

def logout_view(request):
    logout(request)
    return redirect('login')

        
