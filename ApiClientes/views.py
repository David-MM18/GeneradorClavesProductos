from rest_framework import viewsets
from rest_framework.permissions import AllowAny # O utiliza tu permiso de autenticación
from .models import ClientTable, ClientTypeTable
from .serializers import ClientSerializer, ClientTypeSerializer

# ==========================================================
# 1. ViewSet para Tipos de Cliente (ClientTypeTable)
# ==========================================================
class ClientTypeViewSet(viewsets.ModelViewSet):
    """
    ViewSet que proporciona las operaciones CRUD para los Tipos de Cliente.
    Permite listar, crear, recuperar, actualizar y eliminar tipos de cliente.
    """
    queryset = ClientTypeTable.objects.all()
    serializer_class = ClientTypeSerializer
    # permission_classes = [IsAuthenticated] # Usa tu clase de permiso requerida
    permission_classes = [AllowAny] 
    
    # Opcional: Para ordenar por un campo (ej: 'type_name' si existiera)
    # def get_queryset(self):
    #     return ClientTypeTable.objects.all().order_by('id')

# ==========================================================
# 2. ViewSet para Clientes (ClientTable)
# ==========================================================
class ClientViewSet(viewsets.ModelViewSet):
    """
    ViewSet que proporciona las operaciones CRUD para la tabla de Clientes.
    Maneja la lógica de validación de email y la relación con ClientTypeTable.
    """
    queryset = ClientTable.objects.all()
    serializer_class = ClientSerializer
    # permission_classes = [IsAuthenticated] # Usa tu clase de permiso requerida
    permission_classes = [AllowAny]

    # Opcional: Podemos sobreescribir métodos si necesitamos lógica de negocio
    # antes de guardar o si necesitas filtrar el queryset.

    # Ejemplo opcional para filtrar clientes por tipo (si quisieras):
    def get_queryset(self):
         queryset = ClientTable.objects.all()
         type_id = self.request.query_params.get('type_id')
         if type_id is not None:
             queryset = queryset.filter(id_client_type=type_id)
         return queryset