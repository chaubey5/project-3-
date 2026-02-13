from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from startups.models import Startup, InvestmentApplication  # Purane models
from .models import InvestorProfile, InvestmentDeal       # Naye models
from django.contrib.auth import views as auth_views # Ye line missing hai

@login_required
def investor_dashboard(request):
    """Investor dashboard with safety check for profile"""
    
    # 1. Profile check (404 ki jagah redirect ya empty handle)
    investor = InvestorProfile.objects.filter(user=request.user).first()

    if not investor:
        # Agar profile nahi hai, toh ek welcome page dikhao ya redirect karo
        # Filhal hum ek "Complete Profile" message ke saath render kar rahe hain
        return render(request, 'investors/no_profile_alert.html')

    # 2. Stats calculate karna (Existing Logic)
    total_startups = Startup.objects.filter(approved=True).count()
    my_deals = InvestmentDeal.objects.filter(investor=investor)
    
    context = {
        'total_startups': total_startups,
        'my_investments': my_deals.filter(status='ACCEPTED').count(),
        'pending_deals': my_deals.filter(status='PENDING').count(),
        'recent_startups': Startup.objects.filter(approved=True).order_by('-id')[:4],
        'my_deals': my_deals,
    }
    return render(request, 'investors/dashboard.html', context)


@login_required
def view_startups(request):
    """Startups search aur filter karne ke liye"""
    startups = Startup.objects.filter(approved=True)
    
    niche_filter = request.GET.get('niche')
    stage_filter = request.GET.get('stage')
    
    if niche_filter:
        startups = startups.filter(niche__icontains=niche_filter)
    if stage_filter:
        startups = startups.filter(stage=stage_filter)
        
    categories = ["FinTech", "EdTech", "SaaS", "E-commerce", "Logistics", "AI"]
    recommended = Startup.objects.filter(approved=True, valuation__gte=50000000)[:3]
    
    context = {
        'startups': startups,
        'recommended': recommended,
        'categories': categories,
    }
    return render(request, 'investors/startup_list.html', context)

@login_required
def startup_detail(request, startup_id):
    """Startup ki detailed profile dekhne ke liye"""
    startup = get_object_or_404(Startup, id=startup_id)
    return render(request, 'investors/startup_detail.html', {'startup': startup})

@login_required
def apply_to_startup(request, startup_id):
    """Naya view: Investor ka startup pe invest karne ka action"""
    if request.method == 'POST':
        startup = get_object_or_404(Startup, id=startup_id)
        investor = get_object_or_404(InvestorProfile, user=request.user)
        
        InvestmentDeal.objects.create(
            investor=investor,
            startup=startup,
            amount_offered=request.POST.get('amount'),
            equity_asked=request.POST.get('equity'),
            message=request.POST.get('message'),
            status='PENDING'
        )
        return redirect('investor_dashboard')

# --- Admin/Bulk Management Views ---

@login_required
def bulk_manage_page(request):
    startups = Startup.objects.all().order_by('-id')
    return render(request, 'investors/bulk_manage.html', {'startups': startups})

@login_required
def bulk_update_startups(request):
    if request.method == 'POST':
        startup_ids = request.POST.getlist('startup_ids')
        action = request.POST.get('action')
        
        if action == 'approve':
            Startup.objects.filter(id__in=startup_ids).update(approved=True)
        elif action == 'delete':
            Startup.objects.filter(id__in=startup_ids).delete()
            
    return redirect('bulk_manage_page')



from .forms import InvestorProfileForm

@login_required
def setup_profile(request):
    # Agar profile pehle se hai toh dashboard bhej do
    if InvestorProfile.objects.filter(user=request.user).exists():
        return redirect('investor_dashboard')

    if request.method == 'POST':
        form = InvestorProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('investor_dashboard')
    else:
        form = InvestorProfileForm()
    
    return render(request, 'investors/setup_profile.html', {'form': form})

@login_required
def investor_dashboard(request):
    investor = InvestorProfile.objects.filter(user=request.user).first()

    # AGAR PROFILE NAHI HAI, TOH SETUP PAGE PE BHEJO
    if not investor:
        return redirect('setup_profile')

    # ... Baaki ka dashboard logic jo pehle likha tha ...
    total_startups = Startup.objects.filter(approved=True).count()
    my_deals = InvestmentDeal.objects.filter(investor=investor)
    
    context = {
        'total_startups': total_startups,
        'my_deals': my_deals,
        # ... baaki context ...
    }
    return render(request, 'investors/dashboard.html', context)