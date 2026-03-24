from django.shortcuts import render,redirect
from .models import ServiceHistory,ServiceType
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
@login_required
def viewServiceHistory(req):
    if req.user.role!='customer':
        messages.error(req, "Unauthorized access")
        return redirect('login')
    services = ServiceHistory.objects.filter(
        customer=req.user
    ).select_related('vehicle', 'service_type', 'mechanic').order_by('-service_date')

    return render(req, "customer/servicehistory.html", {
        "services": services
    })
    