from django.contrib import admin
from .models import Seance

@admin.register(Seance)
class SeanceAdmin(admin.ModelAdmin):
    list_display = ('matiere', 'salle', 'enseignant', 'date', 'heure_debut', 'heure_fin')
    list_per_page = 20
    actions = ['delete_selected']
    
    def has_add_permission(self, request):
        """Admin et enseignants peuvent ajouter des séances"""
        return (request.user.is_superuser or 
                (request.user.is_staff and request.user.groups.filter(name='Admin').exists()) or
                request.user.groups.filter(name='Enseignant').exists())
    
    def has_change_permission(self, request, obj=None):
        """Admin et enseignants peuvent modifier des séances"""
        return (request.user.is_superuser or 
                (request.user.is_staff and request.user.groups.filter(name='Admin').exists()) or
                request.user.groups.filter(name='Enseignant').exists())
    
    def has_delete_permission(self, request, obj=None):
        """Seuls les admin peuvent supprimer des séances"""
        return request.user.is_superuser or (request.user.is_staff and request.user.groups.filter(name='Admin').exists())
    
    def has_view_permission(self, request, obj=None):
        """Tout le monde peut voir les séances"""
        return True
