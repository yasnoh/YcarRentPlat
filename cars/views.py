from django.shortcuts import render, get_object_or_404, redirect
from .models import Car, Rental, City
from .forms import RegisterForm, RentalForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required  # اضافه شده


def car_list(request):
    cars = Car.objects.all()
    cities = City.objects.all()

    city_id = request.GET.get('city')
    if city_id:
        cars = cars.filter(city_id=city_id)

    context = {
        'cars': cars,
        'cities': cities
    }
    return render(request, 'cars/car_list.html', context)


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars/car_detail.html', {'car': car})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('car_list')
    else:
        form = RegisterForm()
    return render(request, 'cars/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('car_list')
    else:
        form = AuthenticationForm()
    return render(request, 'cars/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('car_list')


@login_required
def create_rental(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        form = RentalForm(request.POST)
        if form.is_valid():
            rental = form.save(commit=False)
            rental.car = car
            rental.user = request.user

            start_date = form.cleaned_data.get('start_date')
            end_date = form.cleaned_data.get('end_date')
            days = (end_date - start_date).days

            if days > 0:
                rental.total_price = days * car.daily_price
                rental.save()
                return redirect('car_list')
            else:
                form.add_error('end_date', 'تاریخ پایان باید بعد از تاریخ شروع باشد.')
    else:
        form = RentalForm()

    return render(request, 'cars/create_rental.html', {'form': form, 'car': car})


@login_required
def my_rentals(request):
    rentals = Rental.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'cars/my_rentals.html', {'rentals': rentals})


# --- بخش جدید: امکانات مدیر ---

@staff_member_required
def admin_rentals(request):
    # دریافت تمام رزروها برای نمایش به مدیر
    rentals = Rental.objects.all().order_by('-created_at')
    return render(request, 'cars/admin_rentals.html', {'rentals': rentals})


@staff_member_required
def approve_rental(request, pk):
    rental = get_object_or_404(Rental, pk=pk)
    rental.status = Rental.Status.APPROVED  # تغییر وضعیت به تأیید شده
    rental.save()
    return redirect('admin_rentals')


@staff_member_required
def reject_rental(request, pk):
    rental = get_object_or_404(Rental, pk=pk)
    rental.status = Rental.Status.REJECTED  # تغییر وضعیت به رد شده
    rental.save()
    return redirect('admin_rentals')