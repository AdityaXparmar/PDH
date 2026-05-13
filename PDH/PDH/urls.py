"""
URL configuration for PDH project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import *
from retailer.views import *
from wholesaler.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('register-user/', register_user, name='register_user'),
    path('login/', login_view, name='login'),
    path('login-user/', login_user, name='login_user'),
    path('retailer/retailer_dashboard/', retailer_dashboard_view),
    path('wholesaler/wholesaler_dashboard/', wholesaler_dashboard_view),
    path('logout/', logout_page),
    path('wholesaler/add_medicine/', wholesaler_add_medicine, name='add_medicine_wholesaler'),
    path('search-medicines/', search_medicines, name='search_medicines'),
    path('wholesaler/orders_received/', orders_received, name='orders_received'),
    path('retailer/my_orders/', my_orders, name='my_orders'),
    path('wholesaler/update_stock/', update_stock, name='update_stock'),
    path('wholesaler/orders_received/', orders_received, name="orders_received"),
    path('retailer/order/<int:order_id>/generate-otp/', generate_pickup_otp, name='generate_pickup_otp'),
    path('wholesaler/order/<int:order_id>/verify-otp/', verify_pickup_otp, name='verify_pickup_otp'),
    path('verify_otp/', verify_otp_and_reset_password, name="verify_otp"),
    path('forgot_password/', forgot_password_view, name="forgot_password")
]
