from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from tenants.models import Tenant
from pg.models import Bed
from billing.models import Rent

def is_owner(user):
    return user.is_staff

@login_required
@user_passes_test(is_owner)
def owner_dashboard(request):
    context = {
        'tenants_count': Tenant.objects.count(),
        'occupied_beds': Bed.objects.filter(is_occupied=True).count(),
        'pending_rent': Rent.objects.filter(status='UNPAID').count(),
    }
    return render(request, 'dashboard/owner_dashboard.html', context)
