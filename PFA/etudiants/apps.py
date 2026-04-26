from django.apps import AppConfig


class EtudiantsConfig(AppConfig):
    name = 'etudiants'

    def ready(self):
        import etudiants.signals
