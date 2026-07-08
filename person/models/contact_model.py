from django.db import models
from .person_model import Person


class Contact(models.Model):
    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="contacts")
    email = models.EmailField(blank=True, null=True)
    mobile = models.CharField(max_length=20, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "contacts"