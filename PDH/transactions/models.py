from django.db import models
from home.models import User
from wholesaler.models import wholesaler_medicine

# Create your models here.
class Order(models.Model):
    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("COMPLETED", "Completed"),
    ]

    retailer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="retailer_orders",
        limit_choices_to={"role": "retailer"}
    )

    wholesaler = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="wholesaler_orders",
        limit_choices_to={"role": "wholesaler"}
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ACTIVE"
    )

    pickup_otp = models.CharField(max_length=6, null=True, blank=True)
    otp_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    wholesaler_medicine = models.ForeignKey(
        wholesaler_medicine,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()