from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(wholesaler_medicine)
class wholesaler_medicineAdmin(admin.ModelAdmin):
    list_display = [
        "wholesaler", 
        "medicine_name", 
        "medicine_quantity", 
        "medicine_name__med_type",
        "medicine_name__med_short_composition1",
        "medicine_name__med_short_composition2",
    ]
    # readonly_fields = ("wholesaler", "medicine_name", "medicine_quantity")

    # def has_add_permission(self, request):
    #     return False
    
    search_fields = (
        "wholesaler__username",
        "wholesaler__email",
        "medicine_name__med_name",
    )

    def has_delete_permission(self, request, obj = ...):
        return False