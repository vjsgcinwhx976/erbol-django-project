from django.apps import AppConfig


class ErbolConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Erbol'
    def ready(self):
        import Erbol.signals


