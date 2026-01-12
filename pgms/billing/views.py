from django.shortcuts import render, redirect
from datetime import date
from tenants.models import Tenant
from .models import Rent

def generate_rent(request):
    today = date.today()
    month_start = today.replace(day=1)

    tenants = Tenant.objects.filter(is_active=True)

    for tenant in tenants:
        # Avoid duplicate rent
        rent_exists = Rent.objects.filter(
            tenant=tenant,
            month=month_start
        ).exists()

        if not rent_exists:
            amount = tenant.bed.room.rent_per_bed
            Rent.objects.create(
                tenant=tenant,
                month=month_start,
                amount=amount,
                status='DUE'
            )

    return redirect('rent_list')


def rent_list(request):
    rents = Rent.objects.select_related('tenant').order_by('-month')
    return render(request, 'billing/rent_list.html', {'rents': rents})
