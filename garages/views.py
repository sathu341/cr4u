from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
# Create your views here.
from appointments.models import Appointment 
from django.contrib import messages
from .models import Garage
from .forms import GarageForm
from django.shortcuts import get_object_or_404
@login_required
def add_garage(request):
    # Allow only garage owners
    if request.user.role != 'owner':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    # Prevent duplicate garage creation
    if Garage.objects.filter(owner=request.user).exists():
        messages.info(request, "You already added your garage")
        return redirect('owner_dashboard')

    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')

        Garage.objects.create(
            owner=request.user,
            name=name,
            phone=phone,
            address=address,
            city=city
        )

        messages.success(request, "Garage added successfully")
        return redirect('owner_dashboard')

    return render(request, 'owner/add_garage.html')


@login_required
def manage_garage(request, garage_id=None):
    # Only owner allowed
    if request.user.role != 'owner':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    garage = None
    if garage_id:
        garage = get_object_or_404(Garage, id=garage_id, owner=request.user)

    if request.method == 'POST':
        form = GarageForm(request.POST, instance=garage)
        if form.is_valid():
            g = form.save(commit=False)
            g.owner = request.user
            g.save()
            messages.success(request, "Garage saved successfully")
            return redirect('manage_garage')
    else:
        form = GarageForm(instance=garage)

    garages = Garage.objects.filter(owner=request.user)

    return render(request, 'owner/manage_garage.html', {
        'form': form,
        'garages': garages,
        'edit_garage': garage
    })


@login_required
def delete_garage(request, garage_id):
    garage = get_object_or_404(Garage, id=garage_id, owner=request.user)
    garage.delete()
    messages.success(request, "Garage deleted successfully")
    return redirect('manage_garage')



from django.db.models import Count, Sum
from datetime import date

from service.models import ServiceType

@login_required
def reports_analytics(request):
    if request.user.role != 'owner':
        return redirect('login')

    garages = Garage.objects.filter(owner=request.user)
    selected_garage_id = request.GET.get('garage')

    context = {'garages': garages}

    if selected_garage_id:
        garage = Garage.objects.get(id=selected_garage_id, owner=request.user)

        total_jobs = Appointment.objects.filter(garage=garage).count()
        completed_jobs = Appointment.objects.filter(
            garage=garage, status='completed'
        ).count()

        pending_jobs = Appointment.objects.filter(
            garage=garage
        ).exclude(status='completed').count()

        # Revenue (only completed services)
        total_revenue = Appointment.objects.filter(
            garage=garage, status='completed'
        ).aggregate(
            total=Sum('service_type__base_price')
        )['total'] or 0

        # Service-wise revenue
        service_revenue = Appointment.objects.filter(
            garage=garage, status='completed'
        ).values(
            'service_type__name'
        ).annotate(
            revenue=Sum('service_type__base_price'),
            count=Count('id')
        )

        # Mechanic performance
        mechanic_performance = Appointment.objects.filter(
            garage=garage
        ).values(
            'mechanic__username'
        ).annotate(
            jobs=Count('id')
        )

        context.update({
            'garage': garage,
            'total_jobs': total_jobs,
            'completed_jobs': completed_jobs,
            'pending_jobs': pending_jobs,
            'total_revenue': total_revenue,
            'service_revenue': service_revenue,
            'mechanic_performance': mechanic_performance,
            'selected_garage_id': selected_garage_id
        })

    return render(request, 'reports/analytics.html', context)
