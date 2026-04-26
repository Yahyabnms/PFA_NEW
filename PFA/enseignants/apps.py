from django.apps import AppConfig


class EnseignantsConfig(AppConfig):
    name = 'enseignants'

    def ready(self):
        import enseignants.signals
