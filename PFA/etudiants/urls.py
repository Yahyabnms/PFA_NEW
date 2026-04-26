from django.urls import path
from . import views

app_name = 'etudiants'

urlpatterns = [
    path('', views.liste_etudiants, name='liste'),
    path('<int:pk>/', views.detail_etudiant, name='detail'),
]
