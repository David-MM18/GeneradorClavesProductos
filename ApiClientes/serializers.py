from rest_framework import serializers
from .models import ClientTable, ClientTypeTable

# ==========================================================
# 1. SERIALIZADOR PARA TIPOS DE CLIENTE (ClientTypeTable)
# ==========================================================

class ClientTypeSerializer(serializers.ModelSerializer):
    """
    Serializador básico para gestionar la tabla de tipos de cliente.
    """
    class Meta:
        model = ClientTypeTable
        # Se asume que ClientTypeTable tiene campos como 'type_name' o 'description'
        # Si el modelo solo tiene 'id', esto se ajustaría automáticamente.
        fields = '__all__'
        read_only_fields = ['id']

# ==========================================================
# 2. SERIALIZADOR PARA CLIENTES (ClientTable)
# ==========================================================

class ClientSerializer(serializers.ModelSerializer):
    """
    Serializador para registrar y gestionar la tabla de clientes.
    """
    
    # Campo obligatorio para la FK
    id_client_type = serializers.PrimaryKeyRelatedField(
        queryset=ClientTypeTable.objects.all(),
        required=True 
    )
    
    
    class Meta:
        model = ClientTable
        fields = ['id', 'name', 'phone', 'address', 'id_client_type']
    
    # ====================================================
    # FUNCIÓN DE VALIDACIÓN PARA ID ÚNICO (id no repetido)
    # ====================================================
    def validate_id(self, value):
        """
        Verifica que el ID de cliente (CharField) proporcionado
        no exista ya en la base de datos.
        """
        # Solo verificamos la unicidad si estamos creando un nuevo registro (no self.instance).
        if not self.instance: 
            if ClientTable.objects.filter(id=value).exists():
                raise serializers.ValidationError(
                    f"El ID de cliente '{value}' ya está registrado. Por favor, use un ID único."
                )
        # Para PUT/PATCH, no verificamos la existencia si el ID es el mismo que la instancia actual.
        return value
