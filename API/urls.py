from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/peliculas/', views.PeliculaListAPIView.as_view(), name='peliculas-api'),
]