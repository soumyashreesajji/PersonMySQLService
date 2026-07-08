from django.db import models
from .person_model import Person


class SocialProfile(models.Model):
    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="social_profiles")
    platform = models.CharField(max_length=50)
    profile_url = models.URLField()

    class Meta:
        db_table = "social_profiles"