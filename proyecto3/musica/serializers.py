from rest_framework import serializers
from musica.models import Vinilos

class VinilosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vinilos
        fields = '__all__'