from django.shortcuts import render
import requests


# URL de la API de peliculas del backend.
API_URL = 'http://127.0.0.1:8000/peliculas/'

def index(request):
	peliculas = []
	error_mensaje = None

	try:
		response = requests.get(API_URL, timeout=5)
		if response.status_code == 200:
			peliculas = response.json()
		else:
			error_mensaje = f'Error al consultar la API: Codigo {response.status_code}'
	except requests.RequestException:
		error_mensaje = (
			"No se pudo conectar con la API. Verifica que el backend este "
			"corriendo en el puerto 8000."
		)

	context = {
		'peliculas': peliculas,
		'total': len(peliculas),
		'error_mensaje': error_mensaje,
	}
	return render(request, 'index2.html', context)
