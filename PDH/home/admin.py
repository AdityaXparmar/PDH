from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .models import *

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User

    list_display = (
        'username',
        'email',
        'role',
        'organization_name',
        'phone_number',
        'is_staff',
        'is_active',
        'drug_license_number',
        'aadhar_number',
        'owner_name',
        'date_joined',
    )

    list_filter = ('role', 'is_staff', 'is_active')

    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': (
                'role',
                'organization_name',
                'drug_license_number',
                'aadhar_number',
                'owner_name',
                'phone_number',
            )
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {
            'fields': (
                'role',
                'organization_name',
                'drug_license_number',
                'aadhar_number',
                'owner_name',
                'phone_number',
            )
        }),
    )


class MedicinesAdmin(admin.ModelAdmin):
    list_display = [
        'med_name',
        'med_price',
        'med_manufacturer_name']

admin.site.register(Medicines, MedicinesAdmin)

