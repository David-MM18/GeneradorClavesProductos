from rest_framework import serializers
from .models import UserTable, RoleTable

# --- Serializer para RoleTable ---
class RoleTableSerializer(serializers.ModelSerializer):
    """
    Serializer para la tabla de roles.
    """
    class Meta:
        model = RoleTable
        fields = '__all__' # Incluye todos los campos

# --- Serializer para UserTable ---
class UserTableSerializer(serializers.ModelSerializer):
    """
    Serializer para la tabla de usuarios.
    Maneja la serialización/deserialización del usuario.
    """
    # Muestra el objeto RoleTable completo en lugar del id_role
    id_role = RoleTableSerializer(read_only=True)
    # Campo para escribir el ID del rol al crear/actualizar
    id_position = serializers.PrimaryKeyRelatedField(
        queryset=RoleTable.objects.all(),
        source='id_role', # Mapea este campo al campo id_role del modelo
        write_only=True # Solo se usa para escribir datos (POST/PUT)
    )

    class Meta:
        model = UserTable
        # Nota: 'password' se excluye en 'read_only_fields' para no mostrarlo,
        # pero lo incluimos en 'fields' para poder escribirlo.
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'is_active', 'date_joined', 'superuser', 'id_role', 'id_position',
            'password'
        ]
        # Campos que solo se muestran (no se pueden modificar/no tienen sentido modificarlos)
        read_only_fields = ['id', 'date_joined', 'id_role']
        # Configuraciones adicionales para campos específicos
        extra_kwargs = {
            'password': {'write_only': True} # Campo solo para escribir (nunca se lee)
        }

    # Sobrescribir el método create para hashear la contraseña
    def create(self, validated_data):
        # La contraseña ya está en validated_data gracias a extra_kwargs
        password = validated_data.pop('password')
        user = UserTable.objects.create(**validated_data)
        # Aquí deberías hashear la contraseña si estás usando tu modelo
        # para autenticación. Si es un modelo simple, puedes dejarlo así,
        # pero lo **RECOMENDABLE** es hashear siempre:
        # user.set_password(password) # Si UserTable heredara de AbstractBaseUser
        user.password = password # **Solo para un modelo que no hereda de AbstractUser/BaseUser**
        user.save()
        return user

    # Sobrescribir el método update para hashear la nueva contraseña si se proporciona
    def update(self, instance, validated_data):
        # Si 'password' está en los datos de la petición, la manejamos
        password = validated_data.pop('password', None)
        
        # Primero actualizamos los otros campos
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Si se proporcionó una nueva contraseña, la actualizamos
        if password:
            # Aquí deberías hashear la contraseña:
            # instance.set_password(password)
            instance.password = password # **Solo para un modelo que no hereda de AbstractUser/BaseUser**

        instance.save()
        return instance