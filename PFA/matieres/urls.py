from django.urls import path
from . import views

app_name = 'matieres'

urlpatterns = [
    path('', views.liste_matieres, name='liste'),
    path('<int:pk>/', views.detail_matiere, name='detail'),
]
