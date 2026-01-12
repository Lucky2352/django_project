from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from billing.models import Rent

@login_required
def tenant_dashboard(request):
    tenant = request.user.tenant  # one-to-one link

    rents = Rent.objects.filter(tenant=tenant)

    return render(request, 'tenants/dashboard.html', {
        'tenant': tenant,
        'rents': rents
    })
