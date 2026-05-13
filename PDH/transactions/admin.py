from django.contrib import admin
from .models import Order, OrderItem

# Inline admin for OrderItem so items appear inside Order
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('wholesaler_medicine', 'quantity')
    can_delete = False

# Order admin
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id', 
        'retailer', 
        'wholesaler', 
        'status', 
        'otp_verified', 
        'pickup_otp',
        'created_at', 
        'completed_at'
    )
    list_filter = ('status', 'otp_verified', 'created_at', 'completed_at')
    search_fields = (
        'retailer__username', 
        'retailer__organization_name',
        'wholesaler__username', 
        'wholesaler__organization_name',
        'items__wholesaler_medicine__medicine_name__med_name'
    )
    readonly_fields = ('pickup_otp', 'created_at', 'completed_at')
    inlines = [OrderItemInline]

    # Optional: show a custom display of items in list view
    def order_items_summary(self, obj):
        return ", ".join([
            f"{item.wholesaler_medicine.medicine_name.med_name} ({item.quantity})"
            for item in obj.items.all()
        ])
    order_items_summary.short_description = "Order Items"
