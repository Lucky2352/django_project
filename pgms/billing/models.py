from django.db import models
from tenants.models import Tenant

class Rent(models.Model):
    STATUS_CHOICES = (
        ('PAID', 'Paid'),
        ('DUE', 'Due'),
    )

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    month = models.DateField()
    amount = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='DUE')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tenant.name} - {self.month}"
