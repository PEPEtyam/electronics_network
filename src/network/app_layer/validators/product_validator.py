import datetime

from rest_framework.exceptions import ValidationError


class ProductValidator:
    @staticmethod
    def validate_name(name: str):
        if len(name) > 25:
            raise ValidationError("The name of the product cannot be longer than 25 characters")

    @staticmethod
    def validate_release_date(release_date):
        if release_date > datetime.date.today():
            raise ValidationError("The release date of the product cannot be in the future")
