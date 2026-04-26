from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('accounts.urls')),
    path('admin/', admin.site.urls),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts_app')),
    path('seances/', include(('seances.urls', 'seances'), namespace='seances')),
    path('enseignants/', include(('enseignants.urls', 'enseignants'), namespace='enseignants')),
    path('etudiants/', include(('etudiants.urls', 'etudiants'), namespace='etudiants')),
    path('matieres/', include(('matieres.urls', 'matieres'), namespace='matieres')),
    path('salles/', include(('salles.urls', 'salles'), namespace='salles')),
]
