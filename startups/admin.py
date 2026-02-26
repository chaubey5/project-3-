from django.contrib import admin
from .models import Startup, InvestmentApplication, Product

admin.site.register(Startup)
admin.site.register(InvestmentApplication)
admin.site.register(Product)