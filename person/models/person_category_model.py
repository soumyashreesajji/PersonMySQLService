from django.db import models
from .person_model import Person


class PersonCategory(models.Model):
    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="categories")
    category_type = models.CharField(max_length=50)
    category_details = models.TextField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "person_categories"
