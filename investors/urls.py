from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Dashboards & Explore
    path('dashboard/', views.investor_dashboard, name='investor_dashboard'),
    path('explore/', views.view_startups, name='view_startups'),
    
    # Profile Setup
    path('setup-profile/', views.setup_profile, name='setup_profile'),
    
    # Applications & Bids
    path('applications/', views.investor_dashboard, name='investor_applications'),
    path('apply/<int:startup_id>/', views.apply_to_startup, name='apply_to_startup'),
    
    # Details & Management
    path('startup/<int:startup_id>/', views.startup_detail, name='startup_detail'),
    path('manage/', views.bulk_manage_page, name='bulk_manage_page'),
    path('bulk-update/', views.bulk_update_startups, name='bulk_update_startups'),

    # Logout (Directly here)
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]