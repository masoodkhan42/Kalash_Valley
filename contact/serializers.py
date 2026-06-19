from rest_framework import serializers

from .models import Contact
class ContactSerializer(serializers.Serializer):

    firstName = serializers.CharField(
        max_length=100
    )

    lastName = serializers.CharField(
        max_length=100
    )

    email = serializers.EmailField()

    phone = serializers.CharField(
        max_length=20
    )

    message = serializers.CharField()

    

class ContactSerializer(serializers.ModelSerializer):  # noqa: F811
    class Meta:
        model=Contact
        fields="__all__"

        
    
    def validate_phone(self, value):
        if len(value) < 10:
            raise serializers.ValidationError(
                "Phone number must be at least 10 digits."
            )

        return value

            