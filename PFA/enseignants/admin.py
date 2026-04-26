from django.contrib import admin
from .models import Enseignant

@admin.register(Enseignant)
class EnseignantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'email')
    list_per_page = 20
    actions = ['delete_selected']
    
    def has_add_permission(self, request):
        """Seuls les admin peuvent ajouter des enseignants"""
        return request.user.is_superuser or (request.user.is_staff and request.user.groups.filter(name='Admin').exists())
    
    def has_change_permission(self, request, obj=None):
        """Admin et enseignants peuvent modifier les enseignants"""
        return (request.user.is_superuser or 
                (request.user.is_staff and request.user.groups.filter(name='Admin').exists()) or
                request.user.groups.filter(name='Enseignant').exists())
    
    def has_delete_permission(self, request, obj=None):
        """Seuls les admin peuvent supprimer des enseignants"""
        return request.user.is_superuser or (request.user.is_staff and request.user.groups.filter(name='Admin').exists())
    
    def has_view_permission(self, request, obj=None):
        """Tout le monde peut voir les enseignants"""
        return True
