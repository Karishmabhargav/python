from typing import __all__
from rest_framework import serializers

from api.models import Users
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['id', 'age', 'name', 'email']