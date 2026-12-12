from rest_framework import serializers
from datetime import date

class RegistrationSerializer(serializers.Serializer):
    username = serializers.CharField(
        min_length=3,
        max_length=30
    )
    date_of_birth = serializers.DateField()
    email = serializers.EmailField()

    age = serializers.IntegerField(
        min_value=18,
        max_value=120
    )
    password = serializers.CharField(min_length=8, write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    def validate(self, data):
        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError(
            {"confirm_password": "Passwords do not match."}
        )
        

        return data
    
    def validate_username(self, value):
        if " " in value:
            raise serializers.ValidationError(
            "Username cannot contain spaces."
        )

        return value
    
    def validate_date_of_birth(self, value):
        if value > date.today():
            raise serializers.ValidationError(
            "Date of birth cannot be in the future."
        )
        

        return value
    def validate_email(self, value):
        return value.strip().lower()

class PaginationSerializer(serializers.Serializer):
    page = serializers.IntegerField(min_value=1)
    limit = serializers.IntegerField(min_value=1, max_value=100)

class SkillsSerializer(serializers.Serializer):
    skills = serializers.ListField(
        child=serializers.JSONField(),
        min_length=1
    )

    def validate_skills(self, value):
        if not all(isinstance(skill, str) for skill in value):
            raise serializers.ValidationError(
                "Every skill must be a string."
            )
        return value