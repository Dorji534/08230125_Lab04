from django.shortcuts import render
from .models import LearningJourney, AboutMe

# View for the Learning Journey page
def index(request):
    journey = LearningJourney.objects.all()
    return render(request, 'index.html', {'journey': journey})

   

# View for the About Me page
def about_me(request):
    about = AboutMe.objects.all()
    return render(request, 'aboutMe.html', {'about': about})