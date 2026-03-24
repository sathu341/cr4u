from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth import authenticate, login as auth_login 
from django.contrib.auth.decorators import login_required
from mechanics.models import Mechanic
from django.shortcuts import render, get_object_or_404
from garages.models import Garage
from appointments.models import Appointment
from vehicles.models  import Vehicle,Prediction

from django.conf import settings
import joblib
import os
# Create your views here.
def index(request):
    return render(request,'index.html')


def aboutus(request):
    return render(request,"aboutus.html")


from django.contrib.auth import login
from django.contrib import messages
from .models import User

import re
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

def register_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        role = request.POST.get('role')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        # Username Validation
        if len(username) < 3:
            messages.error(request, "Username must be at least 3 characters")
            return redirect('register')

        # Email uppercase validation
        if email != email.lower():
            messages.error(request, "Email should not contain uppercase letters")
            return redirect('register')

        # Email pattern validation
        email_pattern = r'^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'
        if not re.match(email_pattern, email):
            messages.error(request, "Invalid email format")
            return redirect('register')

        # Phone validation (10 digits)
        phone_pattern = r'^[6-9]\d{9}$'
        if not re.match(phone_pattern, phone):
            messages.error(request, "Enter valid 10 digit phone number")
            return redirect('register')

        # Password validation
        password_pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
        if not re.match(password_pattern, password):
            messages.error(
                request,
                "Password must contain 8 characters, uppercase, lowercase, number and special character"
            )
            return redirect('register')

        # Password match
        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # Email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, 'registration.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)

            # Role-based redirect
            if user.role == 'admin':
                return redirect('admin_dashboard')

            elif user.role == 'owner':
                return redirect('owner_dashboard')

            elif user.role == 'mechanic':
                mechanic = Mechanic.objects.filter(mechanics=user).first()

                if mechanic:
                    return redirect('mechanic_dashboard')
                else:
                    return redirect('mechanic_additional_detail')

            else:
                return redirect('customer_dashboard')

        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')

@login_required
def customer_dashboard(request):
    # Extra safety: allow only customers
    if request.user.role != 'customer':
        messages.error(request, "Unauthorized access")
        return redirect('login')
   
    prediction=Prediction.objects.populate('vehicle').filter()
    return render(request, 'dashboard/customer_dashboard.html',{'prediction':prediction})
@login_required
def owner_dashboard(request):
    if request.user.role != 'owner':
        messages.error(request, "Unauthorized access")
        return redirect('login')
    
    return render(request, 'dashboard/owner_dashboard.html')
@login_required
def list_mechanic(request):
    if request.user.role != 'owner':
        return redirect('login')

    # Get the garage of this owner
    garage = get_object_or_404(Garage, owner=request.user)

    # Get mechanics belonging to this garage
    mechanics = Mechanic.objects.filter(garage=garage)

    return render(
        request,
        'owner/listmechanic.html',
        {'mechanics': mechanics}
    )

@login_required
def mechanic_dashboard(request):
    if request.user.role != 'mechanic':
        return redirect('login')

    # Latest assigned appointment
    appointment = Appointment.objects.filter(
        mechanic=request.user
    ).select_related(
        'customer', 'vehicle', 'service_type'
    ).order_by('-appointment_date', '-appointment_time').first()

    return render(
        request,
        'dashboard/mechanic_dashboard.html',
        {'appointment': appointment}
    )

    

from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    return redirect('login')

#perdiction
# 
# Load model once (FAST)
MODEL_PATH = os.path.join(settings.BASE_DIR, "service_model.pkl")
COLUMNS_PATH = os.path.join(settings.BASE_DIR, "model_columns.pkl")

model = joblib.load(MODEL_PATH)
model_columns = joblib.load(COLUMNS_PATH)

import pandas as pd
def predict_maintenance(request):
    vehicle=Vehicle.objects.filter(owner=request.user)
    prediction = None

    if request.method == "POST":

        # Get form data
        data = {
            "Mileage": float(request.POST["Mileage"]),
            "Reported_Issues": int(request.POST["Reported_Issues"]),
            "Vehicle_Age": int(request.POST["Vehicle_Age"]),
            "Engine_Size": float(request.POST["Engine_Size"]),
            "Odometer_Reading": float(request.POST["Odometer_Reading"]),
            "Insurance_Premium": float(request.POST["Insurance_Premium"]),
            "Service_History": int(request.POST["Service_History"]),
            "Accident_History": int(request.POST["Accident_History"]),
            "Fuel_Efficiency": float(request.POST["Fuel_Efficiency"]),
            "Last_Service_Year": int(request.POST["Last_Service_Year"]),
            "Last_Service_Month": int(request.POST["Last_Service_Month"]),
            "Days_Since_Last_Service": int(request.POST["Days_Since_Last_Service"]),
            "Warranty_Remaining_Days": int(request.POST["Warranty_Remaining_Days"]),
        }

        # Convert to DataFrame
        df = pd.DataFrame([data])

        # Match training columns
        df = df.reindex(columns=model_columns, fill_value=0)

        # Predict
        result = model.predict(df)[0]

        prediction = "Maintenance Needed ✅" if result == 1 else "No Maintenance Needed ❌"
        if result==1:
            Vehicle.objects.create(
                vehicle=vehicle,
                Mileage=data['Mileage'],
                Vehicle_Age=data['Vehicle_Age'],
                Engine_Size=data['Engine_Size'],
                Odometer_Reading=data['Odometer_Reading'],
                Insurance_Premium=data['Insurance_Premium'],
                Service_History=data['Service_History'],
                Accident_History=data['Accident_History'],
                Fuel_Efficiency=data['Fuel_Efficiency'],
                Last_Service_Year=data['Last_Service_Year'],
                Last_Service_Month=data['Last_Service_Month'],
                Days_Since_Last_Service=data['Days_Since_Last_Service'],
                Warranty_Remaining_Days=data['Warranty_Remaining_Days'],
                prediction_text=prediction


            )


    return render(request, "ai_prediction/vehicle_service_prediction.html", {"prediction": prediction,"vehicle":vehicle})    