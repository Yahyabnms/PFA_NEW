from django.urls import path
from . import views

app_name = 'enseignants'

urlpatterns = [
    path('', views.liste_enseignants, name='liste'),
    path('<int:pk>/', views.detail_enseignant, name='detail'),
]
