def user_groups_context(request):
    """
    Context processor pour ajouter les informations de groupe de l'utilisateur
    à tous les templates
    """
    context = {
        'is_student': False,
    }
    
    if request.user.is_authenticated:
        context['is_student'] = request.user.groups.filter(name='Étudiant').exists()
    
    return context
