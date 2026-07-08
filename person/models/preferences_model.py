from django.db import models
from .person_model import Person


class Preference(models.Model):
    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="preferences")
    language = models.CharField(max_length=50, default="English")
    timezone = models.CharField(max_length=100, default="UTC")
    notification_email = models.BooleanField(default=True)
    notification_sms = models.BooleanField(default=False)

    class Meta:
        db_table = "preferences"