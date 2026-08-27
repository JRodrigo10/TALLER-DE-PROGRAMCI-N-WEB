from rest_framework import serializers

from ..models import Pelicula


class PeliculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pelicula
        fields = ['id', 'titulo', 'director', 'genero', 'anio', 'duracion', 'sinopsis']