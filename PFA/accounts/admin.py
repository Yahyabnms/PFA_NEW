from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django import forms


class CustomUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=[
            ('', 'Sélectionner un rôle'),
            ('admin', 'Admin'),
            ('enseignant', 'Enseignant'),
            ('etudiant', 'Étudiant'),
        ],
        required=True,
        help_text="Sélectionnez le rôle de l'utilisateur"
    )
    
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name', 'role')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            # Assigner l'utilisateur au groupe approprié
            role = self.cleaned_data.get('role')
            if role == 'admin':
                group, created = Group.objects.get_or_create(name='Admin')
                user.groups.add(group)
            elif role == 'enseignant':
                group, created = Group.objects.get_or_create(name='Enseignant')
                user.groups.add(group)
            elif role == 'etudiant':
                group, created = Group.objects.get_or_create(name='Étudiant')
                user.groups.add(group)
        return user


class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        fields = '__all__'


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_groups')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    
    def has_add_permission(self, request):
        """Seuls les staff peuvent ajouter des utilisateurs"""
        return request.user.is_staff
    
    def has_change_permission(self, request, obj=None):
        """Seuls les staff peuvent modifier des utilisateurs"""
        return request.user.is_staff
    
    def has_delete_permission(self, request, obj=None):
        """Seuls les staff peuvent supprimer des utilisateurs"""
        return request.user.is_staff
    
    def has_view_permission(self, request, obj=None):
        """Tout le monde peut voir les utilisateurs"""
        return True
    
    def has_module_permission(self, request):
        """Seuls les staff peuvent voir le module Users dans l'admin"""
        return request.user.is_staff
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',),
        }),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'fields': ('username', 'role'),
        }),
        ('Password', {
            'fields': ('password1', 'password2'),
        }),
        ('Informations personnelles', {
            'fields': ('email', 'first_name', 'last_name'),
        }),
    )
    
    def get_groups(self, obj):
        return ", ".join([group.name for group in obj.groups.all()])
    get_groups.short_description = 'Groupes'


class GroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_permissions_count', 'get_user_count')
    search_fields = ('name',)
    
    def has_add_permission(self, request):
        """Seuls les staff peuvent ajouter des groupes"""
        return request.user.is_staff
    
    def has_change_permission(self, request, obj=None):
        """Seuls les staff peuvent modifier des groupes"""
        return request.user.is_staff
    
    def has_delete_permission(self, request, obj=None):
        """Seuls les staff peuvent supprimer des groupes"""
        return request.user.is_staff
    
    def has_view_permission(self, request, obj=None):
        """Seuls les staff peuvent voir les groupes"""
        return request.user.is_staff
    
    def has_module_permission(self, request):
        """Seuls les staff peuvent voir le module Groups dans l'admin"""
        return request.user.is_staff
    
    def get_permissions_count(self, obj):
        return obj.permissions.count()
    get_permissions_count.short_description = 'Nombre de permissions'
    
    def get_user_count(self, obj):
        return obj.user_set.count()
    get_user_count.short_description = 'Nombre d\'utilisateurs'


# Personnaliser l'interface des groupes
admin.site.unregister(Group)
admin.site.register(Group, GroupAdmin)
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


# Créer une vue pour gérer les rôles rapidement
@admin.action(description='Ajouter au groupe Admin')
def add_to_admin_group(modeladmin, request, queryset):
    admin_group, created = Group.objects.get_or_create(name='Admin')
    for user in queryset:
        user.groups.add(admin_group)
    modeladmin.message_user(request, f'{queryset.count()} utilisateur(s) ajouté(s) au groupe Admin')


@admin.action(description='Ajouter au groupe Enseignant')
def add_to_enseignant_group(modeladmin, request, queryset):
    enseignant_group, created = Group.objects.get_or_create(name='Enseignant')
    for user in queryset:
        user.groups.add(enseignant_group)
    modeladmin.message_user(request, f'{queryset.count()} utilisateur(s) ajouté(s) au groupe Enseignant')


@admin.action(description='Ajouter au groupe Étudiant')
def add_to_etudiant_group(modeladmin, request, queryset):
    etudiant_group, created = Group.objects.get_or_create(name='Étudiant')
    for user in queryset:
        user.groups.add(etudiant_group)
    modeladmin.message_user(request, f'{queryset.count()} utilisateur(s) ajouté(s) au groupe Étudiant')


# Ajouter les actions au CustomUserAdmin
CustomUserAdmin.actions = [add_to_admin_group, add_to_enseignant_group, add_to_etudiant_group]
