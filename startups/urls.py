from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.startup_dashboard, name='startup_dashboard'),
    path('profile/', views.create_or_edit_startup, name='startup_profile'),
    path('apply/<int:investor_id>/', views.apply_to_investor, name='apply_to_investor'),
]
