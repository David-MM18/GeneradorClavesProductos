from django.apps import AppConfig


class ListadoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'listado'
    
    def ready(self):
        # Importa la función de verificación para que se registre
        from . import checks
    
