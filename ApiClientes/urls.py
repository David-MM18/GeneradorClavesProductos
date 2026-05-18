from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClientViewSet, ClientTypeViewSet

# 1. Crear un router
# El DefaultRouter se encarga de generar automáticamente las rutas
# para las operaciones CRUD (listar, crear, recuperar, actualizar, eliminar).
router = DefaultRouter()

# 2. Registrar los ViewSets
# Se registra el ViewSet y se le asigna un prefijo de URL (basename).
# El router generará las rutas completas basadas en estos registros.
router.register(r'tipos', ClientTypeViewSet, basename='client-types') 
router.register(r'clientes', ClientViewSet, basename='clients')

# 3. Definir los patrones de URL
urlpatterns = [
    # Incluimos todas las URLs generadas por el router bajo el prefijo 'gestion/'
    path('gestion/', include(router.urls)),
]

# Rutas generadas automáticamente por el router:
#
# Para Tipos de Cliente (/gestion/tipos/):
# - GET /gestion/tipos/       -> Listar Tipos de Cliente
# - POST /gestion/tipos/      -> Crear nuevo Tipo de Cliente
# - GET /gestion/tipos/{pk}/  -> Obtener detalle de un Tipo
# - PUT/PATCH/DELETE /gestion/tipos/{pk}/ -> Editar/Eliminar Tipo
#
# Para Clientes (/gestion/clientes/):
# - GET /gestion/clientes/       -> Listar Clientes
# - POST /gestion/clientes/      -> Crear nuevo Cliente
# - GET /gestion/clientes/{pk}/  -> Obtener detalle de un Cliente
# - PUT/PATCH/DELETE /gestion/clientes/{pk}/ -> Editar/Eliminar Cliente