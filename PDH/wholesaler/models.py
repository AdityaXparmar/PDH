from django.db import models
from home.models import *
from django.contrib.auth import get_user_model
User = get_user_model()


# Create your models here.
class wholesaler_medicine(models.Model):
    wholesaler = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='medicine_stock',
        limit_choices_to={'role': 'wholesaler'},
    )
    medicine_name = models.ForeignKey(
        Medicines,
        on_delete=models.CASCADE,
        related_name='stock_with_wholesaler'
    )
    medicine_quantity = models.PositiveIntegerField()

    class Meta:
        unique_together = ('wholesaler', 'medicine_name')

    def __str__(self):
        return f"{self.wholesaler} - {self.medicine_name} : {self.medicine_quantity}"