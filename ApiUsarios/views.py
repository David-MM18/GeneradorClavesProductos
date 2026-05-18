from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import UserTable, RoleTable
from .serializers import UserTableSerializer, RoleTableSerializer
# Importa los permisos que necesites (ej. IsAuthenticated, IsAdminUser)
# from rest_framework.permissions import IsAuthenticated

# --- ViewSet para RoleTable (Opcional, pero útil) ---
class RoleTableViewSet(viewsets.ModelViewSet):
    """
    ViewSet para la gestión de roles.
    Permite crear, listar, recuperar, actualizar y eliminar roles.
    """
    queryset = RoleTable.objects.all()
    serializer_class = RoleTableSerializer
    # permission_classes = [IsAdminUser] # Ejemplo de permisos
    # SOBRESCRIBE get_serializer PARA HABILITAR LA CREACIÓN MASIVA
    def get_serializer(self, *args, **kwargs):
        """
        Retorna el serializador, habilitando 'many=True' si la petición es POST 
        y los datos son una lista.
        """
        # Verifica si la petición es de tipo 'POST' (crear)
        if self.request.method == 'POST':
            # Verifica si los datos de la petición (request.data) son una lista
            if isinstance(self.request.data, list):
                # Si es una lista, establece many=True para procesar múltiples objetos
                kwargs['many'] = True
        
        return super().get_serializer(*args, **kwargs)
    
# --- ViewSet para UserTable ---
class UserTableViewSet(viewsets.ModelViewSet):
    """
    ViewSet para la gestión de usuarios.
    Permite crear, listar, recuperar y actualizar usuarios.
    """
    # Filtramos por usuarios activos por defecto al listar
    queryset = UserTable.objects.filter(is_active=True)
    serializer_class = UserTableSerializer
    # permission_classes = [IsAuthenticated] # Ejemplo de permisos

    # GET /users/{pk}/
    def retrieve(self, request, *args, **kwargs):
        # Permite recuperar también usuarios deshabilitados si se pide por ID
        try:
            instance = UserTable.objects.get(pk=kwargs.get('pk'))
        except UserTable.DoesNotExist:
            return Response(
                {"detail": "No encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    # DELETE /users/{pk}/ (Eliminación lógica/Deshabilitar)
    # Se sobrescribe el método 'destroy' para realizar una eliminación lógica
    def destroy(self, request, *args, **kwargs):
        # Obtiene el objeto
        instance = self.get_object()
        # Marca el usuario como inactivo
        instance.is_active = False
        instance.save()
        return Response(
            {'message': f'Usuario {instance.username} deshabilitado con éxito.'},
            status=status.HTTP_204_NO_CONTENT
        )

    # @action personalizada para deshabilitar un usuario
    # POST /users/{pk}/disable/
    @action(detail=True, methods=['post'])
    def disable(self, request, pk=None):
        """
        Deshabilita lógicamente un usuario (is_active = False).
        """
        user = self.get_object()
        if user.is_active:
            user.is_active = False
            user.save()
            return Response(
                {'message': f'Usuario {user.username} deshabilitado.'},
                status=status.HTTP_200_OK
            )
        return Response(
            {'message': f'El usuario {user.username} ya estaba deshabilitado.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # @action personalizada para habilitar un usuario
    # POST /users/{pk}/enable/
    @action(detail=True, methods=['post'])
    def enable(self, request, pk=None):
        """
        Habilita un usuario (is_active = True).
        """
        # Debe buscar entre todos los usuarios (activos e inactivos)
        try:
            user = UserTable.objects.get(pk=pk)
        except UserTable.DoesNotExist:
            return Response(
                {"detail": "No encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        if not user.is_active:
            user.is_active = True
            user.save()
            return Response(
                {'message': f'Usuario {user.username} habilitado.'},
                status=status.HTTP_200_OK
            )
        return Response(
            {'message': f'El usuario {user.username} ya estaba habilitado.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # @action para la eliminación física (opcional y peligroso)
    # DELETE /users/{pk}/delete_physical/
    @action(detail=True, methods=['delete'], url_path='delete-physical')
    def delete_physical(self, request, pk=None):
        """
        Elimina físicamente un usuario de la base de datos (Uso con precaución).
        """
        user = self.get_object()
        user_name = user.username
        user.delete()
        return Response(
            {'message': f'Usuario {user_name} eliminado permanentemente.'},
            status=status.HTTP_204_NO_CONTENT
        )
    
    # SOBRESCRIBE get_serializer PARA HABILITAR LA CREACIÓN MASIVA
    def get_serializer(self, *args, **kwargs):
        """
        Retorna el serializador, habilitando 'many=True' si la petición es POST 
        y los datos son una lista.
        """
        # Verifica si la petición es de tipo 'POST' (crear)
        if self.request.method == 'POST':
            # Verifica si los datos de la petición (request.data) son una lista
            if isinstance(self.request.data, list):
                # Si es una lista, establece many=True para procesar múltiples objetos
                kwargs['many'] = True
        
        return super().get_serializer(*args, **kwargs)