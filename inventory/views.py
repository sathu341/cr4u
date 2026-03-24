
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import SparePart
from .forms import SparePartForm
from garages.models import Garage
from django.urls import reverse

@login_required
def inventory_manage(request):
    if request.user.role != 'owner':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    garages = Garage.objects.filter(owner=request.user)
    selected_garage_id = request.GET.get('garage')

    parts = []
    form = SparePartForm()

    if selected_garage_id:
        garage = get_object_or_404(Garage, id=selected_garage_id, owner=request.user)
        parts = SparePart.objects.filter(garage=garage)

        if request.method == 'POST':
            form = SparePartForm(request.POST)
            if form.is_valid():
                spare = form.save(commit=False)
                spare.garage = garage
                spare.save()
                messages.success(request, "Spare part added successfully")
                return redirect(f"{reverse('inventory_manage')}?garage={garage.id}")

    return render(
        request,
        'inventory/manage_inventory.html',
        {
            'garages': garages,
            'parts': parts,
            'form': form,
            'selected_garage_id': selected_garage_id
        }
    )


@login_required
def edit_spare_part(request, part_id):
    part = get_object_or_404(SparePart, id=part_id)

    form = SparePartForm(instance=part)

    if request.method == 'POST':
        form = SparePartForm(request.POST, instance=part)
        if form.is_valid():
            form.save()
            messages.success(request, "Spare part updated")
            return redirect('inventory_manage')

    return render(request, 'inventory/edit_spare_part.html', {'form': form})


@login_required
def delete_spare_part(request, part_id):
    part = get_object_or_404(SparePart, id=part_id)
    part.delete()
    messages.success(request, "Spare part deleted")
    return redirect('inventory_manage')

