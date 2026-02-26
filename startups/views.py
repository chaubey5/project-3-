from django.shortcuts import get_object_or_404, redirect, render
from .models import InvestmentApplication, Startup, Product
from .forms import StartupForm
from investors.models import InvestorProfile
from django.contrib.auth.decorators import login_required

@login_required
def apply_to_investor(request, investor_id):
    if not request.user.is_startup():
        return redirect('home')

    startup = get_object_or_404(Startup, founder=request.user)
    investor = get_object_or_404(InvestorProfile, id=investor_id)

    if request.method == 'POST':
        message = request.POST.get('message')
        amount = request.POST.get('amount')
        equity = request.POST.get('equity')

        InvestmentApplication.objects.create(
            startup=startup,
            investor=investor,
            message=message,
            amount_requested=amount,
            equity_offered=equity
        )

        return redirect('startup_dashboard')


@login_required
def startup_dashboard(request):
    if not request.user.is_startup():
        return redirect('home')

    startup = Startup.objects.filter(founder=request.user).first()

    products = None
    applications = None

    if startup:
        products = startup.products.all()
        applications = startup.applications.all()

    context = {
        'startup': startup,
        'products': products,
        'applications': applications
    }

    return render(request, 'startups/dashboard.html', context)


@login_required
def create_or_edit_startup(request):
    if not request.user.is_startup():
        return redirect('home')

    startup = Startup.objects.filter(founder=request.user).first()

    if request.method == 'POST':
        form = StartupForm(request.POST, request.FILES, instance=startup)
        if form.is_valid():
            startup_obj = form.save(commit=False)
            startup_obj.founder = request.user
            startup_obj.save()
            return redirect('startup_dashboard')
    else:
        form = StartupForm(instance=startup)

    return render(request, 'startups/startup_form.html', {'form': form})