from rest_framework import serializers
from ..models import Preference


class preferenceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Preference
        fields = '__all__'