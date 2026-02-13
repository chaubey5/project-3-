import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'venturehub.settings')
django.setup()

from django.contrib.auth import get_user_model
from startups.models import Startup

User = get_user_model()

def add_data():
    startups_data = [
        {"name": "Zepto", "niche": "Instant Grocery Delivery", "val": 1400000000, "stage": "Growth Stage", "vision": "Deliver groceries in 10 minutes"},
        {"name": "Swiggy", "niche": "Food Delivery", "val": 10000000000, "stage": "Late Growth", "vision": "Convenience ecosystem"},
        {"name": "Zomato", "niche": "Restaurant Discovery", "val": 12000000000, "stage": "Public Company", "vision": "Better food for more people"},
        {"name": "Ola", "niche": "Ride Sharing", "val": 7000000000, "stage": "Late Growth", "vision": "Mobility for a billion"},
        {"name": "Razorpay", "niche": "FinTech", "val": 7500000000, "stage": "Growth", "vision": "Simplify payments"},
        {"name": "CRED", "niche": "Credit Rewards", "val": 6000000000, "stage": "Growth", "vision": "Reward responsible behavior"},
        {"name": "Meesho", "niche": "Social Commerce", "val": 4900000000, "stage": "Growth", "vision": "Enable small businesses"},
        {"name": "BYJU’S", "niche": "EdTech", "val": 5000000000, "stage": "Late Growth", "vision": "Engaging learning"},
        {"name": "Unacademy", "niche": "EdTech", "val": 3000000000, "stage": "Growth", "vision": "Democratize education"},
        {"name": "Groww", "niche": "Investment", "val": 3000000000, "stage": "Growth", "vision": "Make investing simple"},
        {"name": "PhonePe", "niche": "Digital Payments", "val": 12000000000, "stage": "Growth", "vision": "Financial inclusion"},
        {"name": "Nykaa", "niche": "Beauty E-commerce", "val": 6000000000, "stage": "Public Company", "vision": "Beauty for modern India"},
        {"name": "boAt", "niche": "Electronics", "val": 1400000000, "stage": "Growth", "vision": "Lifestyle electronics"},
        {"name": "Lenskart", "niche": "Eyewear", "val": 4000000000, "stage": "Growth", "vision": "Vision for every Indian"},
        {"name": "OYO", "niche": "Hospitality", "val": 2500000000, "stage": "Late Growth", "vision": "Affordable stays"},
        {"name": "Urban Company", "niche": "Home Services", "val": 2000000000, "stage": "Growth", "vision": "Organized marketplace"},
        {"name": "Blinkit", "niche": "Quick Commerce", "val": 1000000000, "stage": "Growth", "vision": "Groceries in minutes"},
        {"name": "Delhivery", "niche": "Logistics", "val": 3000000000, "stage": "Late Growth", "vision": "Logistics backbone"},
        {"name": "Freshworks", "niche": "SaaS", "val": 4000000000, "stage": "Global Growth", "vision": "Easy business software"},
        {"name": "Paytm", "niche": "FinTech", "val": 5000000000, "stage": "Late Growth", "vision": "Digital payments"},
    ]

    for data in startups_data:
        # Har startup ke liye alag user bana rahe hain (Unique constraint fix)
        username = f"founder_{data['name'].lower().replace(' ', '_')}"
        founder, _ = User.objects.get_or_create(username=username)
        
        startup, created = Startup.objects.get_or_create(
            name=data['name'],
            defaults={
                'founder': founder,
                'niche': data['niche'],
                'valuation': data['val'],
                'stage': data['stage'],
                'vision': data['vision'],
                'approved': True 
            }
        )
        if created:
            print(f"✅ Added: {data['name']}")
        else:
            print(f"⚠️ Skip: {data['name']} already exists")

if __name__ == '__main__':
    add_data()
    print("✨ All 20 Startups Sync Ho Gaye!")