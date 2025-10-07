import re

from rest_framework.exceptions import ValidationError
from django.core.validators import validate_email as django_validate_email


class NetworkNodeValidator:
    @staticmethod
    def validate_name(name: str):
        if len(name) > 50:
            raise ValidationError("The name cannot be longer than 50 characters")

    @staticmethod
    def validate_debt(value):
        if value < 0:
            raise ValidationError("Debt cannot be negative")

    @staticmethod
    def validate_email(email: str):
        try:
            django_validate_email(email)
        except ValidationError:
            raise ValidationError("Invalid email")

    @staticmethod
    def validation_address(country: str, city: str, street: str, house_number: str):
        if len(country) > 100:
            raise ValidationError(
                "Country name cannot be longer than 100 characters")

        if not re.match(r'^[a-zA-Z\s\-]+$', country):
            raise ValidationError("Country name contains invalid characters")

        if len(city) > 100:
            raise ValidationError(
                "City name cannot be longer than 100 characters")

        if not re.match(r'^[a-zA-Z\s\-\.]+$', city):
            raise ValidationError("City name contains invalid characters")

        if len(street) > 200:
            raise ValidationError(
                "Street name cannot be longer than 200 characters")
        if not re.match(r'^[a-zA-Z0-9\s\-\.\,]+$', street):
            raise ValidationError("Street name contains invalid characters")

        if not re.match(r'^[a-zA-Z0-9/\-\s]+$', house_number):
            raise ValidationError("House number contains invalid characters")
