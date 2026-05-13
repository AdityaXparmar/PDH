from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from wholesaler.models import *
from django.db.models import Q
from django.core.paginator import Paginator
from transactions.models import Order, OrderItem
import random
from home.utils import send_email_to_retailer, send_email_to_wholesaler
# Create your views here.

@never_cache
@login_required(login_url='/login/')
def retailer_dashboard_view(request):
    available_medicines = wholesaler_medicine.objects.all()

    retailer_email = request.user.email
    retailer_org_name = request.user.organization_name
    # print(available_medicines)
    search = request.GET.get('search', "").strip()
    if search:
        available_medicines = available_medicines.filter(
            Q(medicine_name__med_name__icontains=search)
        )

    paginator = Paginator(available_medicines, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)


    if request.method == "POST":
        medicine_id = request.POST.get('medicine_id')
        order_quantity = request.POST.get('buy_quantity')

        try:
            order_quantity = int(order_quantity)
        except (TypeError, ValueError):
            order_quantity = 0

        stock_obj = wholesaler_medicine.objects.get(id=medicine_id)

        wholesaler_email = stock_obj.wholesaler.email
        wholesaler_org_name = stock_obj.wholesaler.organization_name

        if order_quantity <= 0:
            print("Invalid quantity")
        elif order_quantity > stock_obj.medicine_quantity:
            print("Not enough stock")
        else:
            print("Order can be placed")

        with transaction.atomic():
            stock = get_object_or_404(
                wholesaler_medicine.objects.select_for_update(),
                id=medicine_id
            )

            if order_quantity <= 0:
                messages.error(request, "Invalid quantity")
                return redirect("/retailer/retailer_dashboard/")
            
            if stock.medicine_quantity < order_quantity:
                messages.error(request, "Insufficient stock")
                return redirect("/retailer/retailer_dashboard/")
            
            order = Order.objects.create(
                retailer=request.user,
                wholesaler=stock.wholesaler
            )

            OrderItem.objects.create(
                order=order,
                wholesaler_medicine=stock,
                quantity=order_quantity
            )

            stock.medicine_quantity -= order_quantity
            stock.save()

            send_email_to_retailer(retailer_email, stock_obj.medicine_name, order_quantity, wholesaler_org_name)
            send_email_to_wholesaler(wholesaler_email, stock_obj.medicine_name, order_quantity, retailer_org_name)

            messages.success(request, "Order placed successfully")
            return redirect("/retailer/my_orders/")

    return render(request, 'retailer/retailer_dashboard.html', {"available_medicines": page_obj, "search": search})


@never_cache
@login_required(login_url='/login/')
def my_orders(request):
    orders = Order.objects.filter(
        retailer=request.user,
        status="ACTIVE"
    ).prefetch_related("items__wholesaler_medicine__medicine_name")
    return render(request, 'retailer/my_orders.html', {"orders": orders})

@never_cache
@login_required(login_url='/login/')
def generate_pickup_otp(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        retailer=request.user,
        status="ACTIVE"
    )

    otp = random.randint(100000, 999999)

    order.pickup_otp = str(otp)
    order.save()

    return render(request, 'retailer/show_otp.html', {"order": order, "otp": otp})