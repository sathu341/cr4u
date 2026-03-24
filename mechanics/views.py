from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from mechanics.forms import MechanicForm 
from mechanics.models import Mechanic

# Create your views here.
@login_required
def mechanic_additional_detail(request):
    print(request.user.role)
    if request.user.role != 'mechanic':
        messages.error(request, "Unauthorized access")
        return redirect('login')

    if Mechanic.objects.filter(mechanics=request.user).exists():
        return redirect('mechanic_dashboard')

    if request.method == 'POST':
        form = MechanicForm(request.POST)
        if form.is_valid():
            mechanic = form.save(commit=False)
            mechanic.mechanics = request.user
            mechanic.status = False  # pending approval
            mechanic.save()

            messages.success(
                request,
                "Details submitted. Waiting for garage approval."
            )
            return redirect('mechanic_dashboard')
    else:
        form = MechanicForm()

    return render(
        request,
        'mechanics/mechanic_additional_detail.html',
        {'form': form}
    )

