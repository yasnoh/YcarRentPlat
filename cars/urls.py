from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('<int:pk>/', views.car_detail, name='car_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('rent/<int:pk>/', views.create_rental, name='create_rental'),
    path('my-rentals/', views.my_rentals, name='my_rentals'),

    # آدرس‌های جدید برای مدیر
    path('management/rentals/', views.admin_rentals, name='admin_rentals'),
    path('management/rentals/<int:pk>/approve/', views.approve_rental, name='approve_rental'),
    path('management/rentals/<int:pk>/reject/', views.reject_rental, name='reject_rental'),
]