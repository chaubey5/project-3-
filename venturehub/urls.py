from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views # Login/Logout ke liye
from .views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('investors/', include('investors.urls')), 
    path('startups/', include('startups.urls')),
    
    # Login Path (Ye zaroori hai error hatane ke liye)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    
    # Home Page
    path('', home, name='home'),
]