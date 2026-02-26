from django.db import models
from django.conf import settings

# Investor ki personal details aur range ke liye
class InvestorProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    investment_range_min = models.DecimalField(max_digits=15, decimal_places=2)
    investment_range_max = models.DecimalField(max_digits=15, decimal_places=2)
    industry_focus = models.CharField(max_length=200, help_text="e.g. AI, FinTech, SaaS")
    location = models.CharField(max_length=200)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Investor: {self.user.username}"

# Jab investor kisi startup pe 'Apply' ya 'Invest' karega
class InvestmentDeal(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Review'),
        ('INTERVIEW', 'Interview Scheduled'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
        ('NEGOTIATING', 'Negotiating'),
    ]

    # Relationships
    investor = models.ForeignKey(InvestorProfile, on_delete=models.CASCADE, related_name='my_deals')
    # Yahan 'startups.Startup' likha hai (app_name.ModelName) taaki error na aaye
    startup = models.ForeignKey('startups.Startup', on_delete=models.CASCADE, related_name='received_offers')
    
    # Deal details
    amount_offered = models.DecimalField(max_digits=15, decimal_places=2)
    equity_asked = models.FloatField(help_text="Percentage (%) of equity you want")
    
    # Message (Yahan placeholder nahi, help_text use kiya hai)
    message = models.TextField(
        blank=True, 
        null=True, 
        help_text="Write a short pitch to the founder"
    )
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    date_applied = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_applied']

    def __str__(self):
        return f"{self.investor.user.username} -> {self.startup.name} ({self.status})"