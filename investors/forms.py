from django import forms
from .models import InvestorProfile

class InvestorProfileForm(forms.ModelForm):
    class Meta:
        model = InvestorProfile
        fields = ['investment_range_min', 'investment_range_max', 'industry_focus', 'location', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Tell us about your investment philosophy...'}),
            'industry_focus': forms.TextInput(attrs={'placeholder': 'e.g. AI, SaaS, FinTech'}),
        }