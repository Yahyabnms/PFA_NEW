from django.contrib import admin
from .models import Matiere

@admin.register(Matiere)
class MatiereAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    list_per_page = 20
    actions = ['delete_selected']
    
    def has_add_permission(self, request):
        """Seuls les admin peuvent ajouter des matières"""
        return request.user.is_superuser or (request.user.is_staff and request.user.groups.filter(name='Admin').exists())
    
    def has_change_permission(self, request, obj=None):
        """Admin et enseignants peuvent modifier les matières"""
        return (request.user.is_superuser or 
                (request.user.is_staff and request.user.groups.filter(name='Admin').exists()) or
                request.user.groups.filter(name='Enseignant').exists())
    
    def has_delete_permission(self, request, obj=None):
        """Seuls les admin peuvent supprimer des matières"""
        return request.user.is_superuser or (request.user.is_staff and request.user.groups.filter(name='Admin').exists())
    
    def has_view_permission(self, request, obj=None):
        """Tout le monde peut voir les matières"""
        return True