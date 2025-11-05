from django.contrib import admin
from .models import LearningJourney, AboutMe

# Register models to appear in admin dashboard
admin.site.register(LearningJourney)
admin.site.register(AboutMe)
