from rest_framework import serializers
from ..models import PersonCategory


class PersonCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = PersonCategory
        fields = '__all__'
