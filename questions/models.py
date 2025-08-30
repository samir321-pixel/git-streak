"""
Represents user-related data in the database.

This class is designed to store and manage information related to a user's data.
It provides a model structure for recording user IDs and is built upon the Django
ORM framework for database interaction.

Attributes:
    user_id: A text field that stores the user identifier. It can be left blank or have
             a null value.
"""
from django.db import models


class UserData(models.Model):
    """
    Represents user-related data in the database.

    This class is designed to store and manage information related to a user's data.
    It provides a model structure for recording user IDs and is built upon the Django
    ORM framework for database interaction.

    Attributes:
        user_id: A text field that stores the user identifier. It can be left blank or have
                 a null value.
    """
    user_id = models.TextField(blank=True, null=True)