from django.urls import path
from . import views

app_name = 'seances'

urlpatterns = [
    path('', views.emploi_du_temps, name='emploi_du_temps'),
    path('liste/', views.liste_seances, name='liste_seances'),
    path('<int:pk>/', views.detail_seance, name='detail'),] 