from django.db import models


class Pelicula(models.Model):
	titulo = models.CharField(max_length=200)
	director = models.CharField(max_length=150)
	genero = models.CharField(max_length=100)
	anio = models.PositiveIntegerField()
	duracion = models.PositiveIntegerField(help_text='Duracion en minutos')
	sinopsis = models.TextField(blank=True)

	class Meta:
		ordering = ['titulo']

	def __str__(self):
		return self.titulo
