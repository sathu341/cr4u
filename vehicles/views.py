from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vehicle
from .forms import VehicleForm


@login_required
def add_vehicle(request):
    # Only customers can add vehicles
    if request.user.role != 'customer':
        messages.error(request, "Only customers can add vehicles")
        return redirect('login')

    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()
            messages.success(request, "Vehicle added successfully")
            return redirect('view_vehicles')
    else:
        form = VehicleForm()

    return render(request, 'vehicles/add_vehicle.html', {'form': form})


@login_required
def view_vehicles(request):
    # Only customers can view their vehicles
    if request.user.role != 'customer':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    vehicles = Vehicle.objects.filter(owner=request.user)

    return render(
        request,
        'vehicles/view_vehicle.html',
        {'vehicles': vehicles}
    )
