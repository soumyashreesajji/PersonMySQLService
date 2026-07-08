from django.db import models
from .person_model import Person

class IdentificationDocument(models.Model):
    id = models.AutoField(primary_key=True)

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="documents")
    doc_type = models.CharField(max_length=50)
    doc_number = models.CharField(max_length=100)
    issue_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    issuing_authority = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        db_table = "identification_documents"