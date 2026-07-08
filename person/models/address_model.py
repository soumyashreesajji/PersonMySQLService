from django.db import models
from .person_model import Person


class Addresses(models.Model):
    ADDRESS_TYPES = (
        ("HOME", "Home"),
        ("OFFICE", "Office"),
        ("PERMANENT", "Permanent"),
        ("TEMPORARY", "Temporary"),
    )

    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="addresses")
    addresses_type = models.CharField(max_length=20,choices=ADDRESS_TYPES)
    line1 = models.CharField(max_length=255)
    line2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "addresses"
