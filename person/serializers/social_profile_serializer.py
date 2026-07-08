from rest_framework import serializers
from ..models import SocialProfile


class SocialProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = SocialProfile
        fields = '__all__'