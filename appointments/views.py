from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import AppointmentForm
from vehicles.models import Vehicle
from django.shortcuts import render, redirect, get_object_or_404 
from garages.models import Garage
from django.contrib.auth import get_user_model
User = get_user_model()
from mechanics.models import Mechanic

from .models import Appointment,ServiceType
@login_required
def book_service(request):
    # Only customers can book services
    if request.user.role != 'customer':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.customer = request.user
            appointment.status = 'booked'
            appointment.save()
            messages.success(request, "Service booked successfully")
            return redirect('customer_dashboard')
    else:
        form = AppointmentForm()
        # show only customer's vehicles
        form.fields['vehicle'].queryset = Vehicle.objects.filter(
            owner=request.user
        )
        form.fields['service_type'].queryset=ServiceType.objects.filter()

    return render(
        request,
        'appointments/book_service.html',
        {'form': form}
    )



@login_required
def update_service_status(request, appointment_id):
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        mechanic=request.user
    )

    if request.method == 'POST':
        appointment.status = request.POST.get('status')
        appointment.save()
        messages.success(request, "Service status updated successfully")

    return redirect('mechanic_dashboard')
@login_required
def view_book_service(request):
    if request.user.role != 'owner':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    garages = Garage.objects.filter(owner=request.user)

    selected_garage_id = request.GET.get('garage')

    appointments = []
    mechanics = []
    # ---------- ASSIGN MECHANIC (POST) ----------
    if request.method == "POST":
        appointment_id = request.POST.get('appointment_id')
        mechanic_id = request.POST.get('mechanic_id')
        print(mechanic_id,appointment_id)
        if not appointment_id or not mechanic_id:
          messages.error(request, "Invalid data submitted")
          return redirect(request.get_full_path())

        appointment = get_object_or_404(Appointment, id=appointment_id)

        mechanic =Mechanic.objects.get(garage=appointment.garage)
       

    # Assign USER (correct)
        appointment.mechanic = mechanic.mechanics
        appointment.status = 'assigned'
        appointment.save()

        messages.success(request, "Mechanic assigned successfully")
        return redirect(f"{request.path}?garage={appointment.garage.id}")
    if selected_garage_id:
        garage = get_object_or_404(
            Garage,
            id=selected_garage_id,
            owner=request.user
        )

        appointments = Appointment.objects.filter(
            garage=garage
        ).order_by('-created_at')

        
        mechanics = Mechanic.objects.filter(
            garage=garage,
           
        )



    return render(
        request,
        'owner/listmechanic.html',
        {
            'garages': garages,
            'appointments': appointments,
            'mechanics': mechanics,
            'selected_garage_id': selected_garage_id
        }
    )

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from appointments.models import Appointment

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from appointments.models import Appointment
from service.models import ServiceHistory


@login_required
def mechanic_assigned_appointments(request):
    if request.user.role != 'mechanic':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    appointments = Appointment.objects.filter(
        mechanic=request.user
    ).select_related(
        'customer', 'vehicle', 'service_type', 'garage'
    )

    if request.method == "POST":
        appointment_id = request.POST.get('appointment_id')
        status = request.POST.get('status')
        notes = request.POST.get('notes')
        service_cost = request.POST.get('service_cost')

        appointment = get_object_or_404(
            Appointment,
            id=appointment_id,
            mechanic=request.user
        )

        appointment.status = status
        appointment.notes = notes
        appointment.save()

        # Save to Service History if completed
        if status == 'completed':
            ServiceHistory.objects.create(
                vehicle=appointment.vehicle,
                customer=appointment.customer,
                mechanic=request.user,
                service_type=appointment.service_type,
                service_cost=service_cost or 0,
                notes=notes
            )

            messages.success(request, "Service completed & notes saved")
        else:
            messages.success(request, "Notes updated successfully")

        return redirect('mechanic_assigned_appointments')

    return render(
        request,
        'mechanics/assigned_appointments.html',
        {'appointments': appointments}
    )

@login_required
def customer_appointments(request):

    # Optional role check
    if request.user.role != "customer":
        return redirect("login")

    appointments = Appointment.objects.filter(
        customer=request.user
    ).select_related(
        'vehicle', 'service_type', 'garage', 'mechanic'
    ).order_by('-created_at')

    return render(request, "customer/view_appointments.html", {
        "appointments": appointments
    })