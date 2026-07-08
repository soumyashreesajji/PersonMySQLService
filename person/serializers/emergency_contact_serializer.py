from rest_framework import serializers
from ..models import EmergencyContact, Person



class EmergencyContactSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    person = serializers.PrimaryKeyRelatedField(queryset=Person.objects.all())
    name = serializers.CharField(max_length=100)
    relationship = serializers.CharField(max_length=100)
    mobile = serializers.CharField(max_length=20)
    phone = serializers.CharField(max_length=50, required=False, allow_blank=True)
    is_primary = serializers.BooleanField(default=False)


    def create(self, validated_data):
        return EmergencyContact.objects.create(**validated_data)


    def update(self, instance, validated_data):
        instance.person = validated_data.get('person', instance.person)
        instance.name = validated_data.get('name', instance.name)
        instance.relationship = validated_data.get('relationship', instance.relationship)
        instance.mobile = validated_data.get('mobile', instance.mobile)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.is_primary = validated_data.get('is_primary', instance.is_primary)

        instance.save()
        return instance