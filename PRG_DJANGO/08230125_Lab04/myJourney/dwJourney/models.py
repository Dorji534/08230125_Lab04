from django.db import models

# Model for Learning Journey Page
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title

# Model for About Me Page
class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    skills = models.CharField(max_length=200)

    def __str__(self):
        return self.name
