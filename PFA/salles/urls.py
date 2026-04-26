from django.urls import path
from . import views

app_name = 'salles'

urlpatterns = [
    path('', views.liste_salles, name='liste'),
    path('<int:pk>/', views.detail_salle, name='detail'),
    path('verifier-disponibilite/', views.verifier_disponibilite, name='verifier_disponibilite'),
]
