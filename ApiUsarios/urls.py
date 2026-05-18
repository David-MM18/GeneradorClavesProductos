from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserTableViewSet, RoleTableViewSet

# Crea un enrutador y registra tus ViewSets
router = DefaultRouter()
router.register(r'users', UserTableViewSet, basename='user')
router.register(r'roles', RoleTableViewSet, basename='role') # Opcional si solo quieres gestionar usuarios

# Las URLs generadas por el router
urlpatterns = [
    # Incluye todas las rutas generadas por el router
    path('', include(router.urls)),
]

#GET	/api/users/	Listar todos los usuarios activos.
#POST	/api/users/	Crear un nuevo usuario.
#GET	/api/users/{id}/	Recuperar un usuario por ID.
#PUT	/api/users/{id}/	Reemplazar/Actualizar completamente un usuario (todos los campos).
#PATCH	/api/users/{id}/	Actualizar parcialmente un usuario.
#DELETE	/api/users/{id}/	Deshabilitar lógicamente el usuario (is_active=False).
#POST	/api/users/{id}/disable/	Deshabilitar lógicamente el usuario (is_active=False).
#POST	/api/users/{id}/enable/	Habilitar lógicamente el usuario (is_active=True).
#DELETE	/api/users/{id}/delete-physical/