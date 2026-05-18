from django.core.checks import register, Error
from django.db.utils import ProgrammingError, OperationalError
from .models import CategoryTable

# Código de error personalizado para la verificación de tabla
E_TABLE_MISSING = 'core.E001'

@register()
def check_required_tables_exist(app_configs, **kwargs):
    """
    Verifica si la tabla 'category_table' es accesible y funcional.
    """
    errors = []
    
    # Intentamos una operación de base de datos simple
    try:
        # Intentar contar los registros forzará a Django a interactuar con la tabla
        CategoryTable.objects.count() 
        
    except ProgrammingError:
        # Ocurre si la tabla no existe o el modelo no coincide con la DB.
        errors.append(
            Error(
                'La tabla de base de datos "category_table" no existe o no es accesible.',
                hint='Asegúrate de que la configuración de DATABASES en settings.py sea correcta y de que hayas ejecutado "python manage.py migrate core --fake-initial" para sincronizar las tablas existentes.',
                id=E_TABLE_MISSING,
            )
        )
    except OperationalError as e:
        # Ocurre si la conexión a la DB falla por completo (credenciales incorrectas, DB apagada, etc.)
        errors.append(
            Error(
                f'Error Operacional: No se pudo conectar a la Base de Datos. Detalles: {e}',
                hint='Verifica que el servidor de PostgreSQL esté funcionando y que las credenciales (HOST, PORT, USER, PASSWORD) en settings.py sean correctas.',
                id='core.E002',
            )
        )
    except Exception as e:
        # Captura cualquier otro error no esperado
        errors.append(
            Error(
                f'Error inesperado al verificar la DB: {e}',
                id='core.E999',
            )
        )
        
    return errors