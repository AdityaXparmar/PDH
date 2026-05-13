from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect
from transactions.models import Order
from django.utils import timezone


# Create your views here.
@never_cache
@login_required(login_url='/login/')
def wholesaler_dashboard_view(request):
    my_medicines = wholesaler_medicine.objects.filter(wholesaler=request.user)

    search = request.GET.get('search', "").strip()
    if search:
        my_medicines = my_medicines.filter(
            Q(medicine_name__med_name__icontains=search)
        )

    paginator = Paginator(my_medicines, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'wholesaler/wholesaler_dashboard.html', {"medicines": page_obj, "search": search})

@never_cache
@login_required(login_url='/login/')
def update_stock(request):
    if request.method == "POST":
        stock_id = request.POST.get("stock_id")
        new_quantity = int(request.POST.get("new_quantity"))

        stock = get_object_or_404(
            wholesaler_medicine,
            id=stock_id,
            wholesaler=request.user
        )

        stock.medicine_quantity += new_quantity
        stock.save()

    return redirect("/wholesaler/wholesaler_dashboard/")

@never_cache
@login_required(login_url='/login/')
def wholesaler_add_medicine(request):
    all_medicines = Medicines.objects.all()
    if request.method == "POST":
        medicine_selected = request.POST.get('medicine_selected')
        medicine_quantity = request.POST.get('medicine_quantity')
        medicine = Medicines.objects.get(id=medicine_selected)

        wholesaler_medicine.objects.create(
            wholesaler=request.user,
            medicine_name=medicine,
            medicine_quantity=medicine_quantity
        )
        print(medicine_selected, " : ", medicine_quantity)
    return render(request, 'wholesaler/add_medicine_wholesaler.html', {'all_medicines': all_medicines})

from django.http import JsonResponse

def search_medicines(request):
    q = request.GET.get("q", "")
    medicines = Medicines.objects.filter(med_name__icontains=q)[:50]
    data = [
        {"id": m.id, "name": m.med_name,"manufacturer":m.med_manufacturer_name, "sc1":m.med_short_composition1, "sc2":m.med_short_composition2}
        for m in medicines
    ]
    return JsonResponse(data, safe=False)

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator


# Create your views here.
@never_cache
@login_required(login_url='/login/')
def wholesaler_dashboard_view(request):
    my_medicines = wholesaler_medicine.objects.filter(wholesaler=request.user)

    search = request.GET.get('search', "").strip()
    if search:
        my_medicines = my_medicines.filter(
            Q(medicine_name__med_name__icontains=search)
        )

    paginator = Paginator(my_medicines, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'wholesaler/wholesaler_dashboard.html', {"medicines": page_obj, "search": search})

@never_cache
@login_required(login_url='/login/')
def wholesaler_add_medicine(request):
    all_medicines = Medicines.objects.all()
    if request.method == "POST":
        medicine_selected = request.POST.get('medicine_selected')
        medicine_quantity = request.POST.get('medicine_quantity')
        medicine = Medicines.objects.get(id=medicine_selected)

        wholesaler_medicine.objects.create(
            wholesaler=request.user,
            medicine_name=medicine,
            medicine_quantity=medicine_quantity
        )
        print(medicine_selected, " : ", medicine_quantity)
    return render(request, 'wholesaler/add_medicine_wholesaler.html', {'all_medicines': all_medicines})

from django.http import JsonResponse
@never_cache
@login_required
def search_medicines(request):
    q = request.GET.get("q", "")
    medicines = Medicines.objects.filter(med_name__icontains=q)[:50]
    data = [
        {"id": m.id, "name": m.med_name,"manufacturer":m.med_manufacturer_name, "sc1":m.med_short_composition1, "sc2":m.med_short_composition2}
        for m in medicines
    ]
    return JsonResponse(data, safe=False)

@never_cache
@login_required(login_url='/login/')
def orders_received(request):
    # Placeholder for now, can fetch orders later
    orders = Order.objects.filter(
        wholesaler=request.user,
        status="ACTIVE"
    ).prefetch_related(
        "items__wholesaler_medicine__medicine_name",
        "retailer"
    )
    return render(request, 'wholesaler/orders_received.html', {"orders": orders})

@never_cache
@login_required(login_url='/login/')
def verify_pickup_otp(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        wholesaler=request.user,
        status="ACTIVE"
    )

    error = None

    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        if entered_otp != order.pickup_otp:
            error = "Invalid OTP. Please try again."
        else:
            order.status = "COMPLETED"
            order.completed_at = timezone.now()
            order.pickup_otp = None
            order.save()

            return redirect("/wholesaler/orders_received/")
    return render(request, 'wholesaler/verify_otp.html', {"order": order, "error": error})