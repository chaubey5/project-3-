from django.contrib import admin
from startups.models import Startup, InvestmentApplication

# Investor app ke admin mein startups ko register karna taaki approval de sakein
admin.site.register(Startup)
admin.site.register(InvestmentApplication)


from .models import InvestorProfile, InvestmentDeal

admin.site.register(InvestorProfile)
admin.site.register(InvestmentDeal)