# startups/views.py mein ye add karein:

from django.shortcuts import render, redirect, get_object_or_404
from .models import Startup, InvestmentApplication
from investors.models import InvestorProfile # Investor ka profile check karne ke liye

def apply_to_investor(request, investor_id):
    # 1. Investor ko dhoondo jise apply karna hai
    investor = get_object_or_404(InvestorProfile, id=investor_id)
    
    # 2. Login user ka startup dhoondo
    try:
        startup = Startup.objects.get(founder=request.user)
    except Startup.DoesNotExist:
        # Agar user ka koi startup nahi hai toh error dikhao ya profile pe bhej do
        return render(request, 'error.html', {'message': 'Pehle apna startup profile banayein!'})

    if request.method == 'POST':
        # 3. Form se data nikalo
        amount = request.POST.get('amount')
        equity = request.POST.get('equity')
        msg = request.POST.get('message')

        # 4. Application save karo
        InvestmentApplication.objects.create(
            startup=startup,
            investor=investor,
            amount_requested=amount,
            equity_offered=equity,
            message=msg
        )
        return redirect('investor_dashboard') # Ya jahan aap bhejnah chahein

    return render(request, 'startups/apply_form.html', {'investor': investor})



def my_applications(request):
    startup = Startup.objects.get(founder=request.user)
    apps = InvestmentApplication.objects.filter(startup=startup)
    return render(request, 'startups/my_apps.html', {'apps': apps})