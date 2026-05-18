from rest_framework import serializers
from .models import (
    ProductsTable, ProductListSupplierTable, 
    AccountPayableDetail, AccountPayable, CategoryTable
)

# Serializador para la tabla de Categorías (solo para referencia en otros serializadores)
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryTable
        fields = '__all__'

# ==========================================================
# 1. SERIALIZADORES DEL CATÁLOGO DE PROVEEDORES
# ==========================================================

class ProductListSupplierSerializer(serializers.ModelSerializer):
    """ Serializador para registrar productos en el catálogo de proveedores. """
    class Meta:
        model = ProductListSupplierTable
        fields = '__all__'

# ==========================================================
# 2. SERIALIZADORES DEL INVENTARIO PRINCIPAL
# ==========================================================

class ProductSerializer(serializers.ModelSerializer):
    """ Serializador de solo lectura para listar productos del inventario (ProductsTable). """
    # Muestra el nombre de la categoría en lugar de solo su ID
    id_category_name = serializers.CharField(source='id_category.name', read_only=True)

    class Meta:
        model = ProductsTable
        fields = '__all__'

class ProductCreationSerializer(serializers.ModelSerializer):
    """ 
    Serializador para la creación de un nuevo producto en el inventario principal.
    Incluye validación de existencia del producto en el catálogo.
    """
    class Meta:
        model = ProductsTable
        fields = ['id_product', 'name', 'description', 'unit_of_measure', 'id_category']
        # No incluimos 'stock_initial' ni 'stock_current' si se manejan por lógica de negocio.

    # Validación para asegurar que el ID de producto ya existe en ProductListSupplierTable
    def validate_id_product(self, value):
        if not ProductListSupplierTable.objects.filter(id_product=value).exists():
            raise serializers.ValidationError(
                f"El código de producto '{value}' no está registrado en el catálogo de proveedores. Regístrelo primero."
            )
        return value

# ==========================================================
# 3. SERIALIZADORES DE COMPRAS (ACCOUNT PAYABLE)
# ==========================================================

class AccountPayableSerializer(serializers.ModelSerializer):
    """ Serializador para el Encabezado de la Factura de Compra (AccountPayable). """
    class Meta:
        model = AccountPayable
        fields = '__all__'
        read_only_fields = ['id', 'date_creation'] 

# ----------------------------------------------------------
# 3.1. DETALLE DE COMPRAS (ACCOUNT PAYABLE DETAIL)
# ----------------------------------------------------------

class AccountPayableDetailSerializer(serializers.ModelSerializer):
    """ 
    Serializador para los detalles de la factura de compra (AccountPayableDetail).
    Cada detalle representa la entrada de un producto específico.
    """
    # Define explícitamente como PrimaryKeyRelatedField. Esto asegura que DRF
    # usa el ID del request para encontrar la instancia del modelo.
    id_account_payable = serializers.PrimaryKeyRelatedField(
        queryset=AccountPayable.objects.all()
    )
    
    # Usado para mostrar el nombre del producto en las lecturas (GET)
    product_name = serializers.CharField(source='id_product.name', read_only=True)

    class Meta:
        model = AccountPayableDetail
        fields = '__all__'
        read_only_fields = ['id']

    # Validación de existencia del producto en el catálogo (CLAVE)
    def validate_id_product(self, value):
        """
        Validar que el producto comprado (id_product) ya esté registrado
        en el catálogo de algún proveedor (ProductListSupplierTable).
        """
        # Esta validación es la que causa el error 400 si el producto no existe previamente.
        # Asumiendo que 'value' es el ID de ProductsTable (o el objeto si DRF lo resolvió)
        # y que el campo 'id_product' en la tabla de proveedores es un código único (str).
        
        # Primero, aseguramos obtener el código de producto para la consulta:
        code_to_check = value
        if isinstance(value, ProductsTable):
            code_to_check = value.id_product # Si es una instancia, usamos el campo de código único
        
        # Realizamos la validación contra la tabla de proveedores.
        if not ProductListSupplierTable.objects.filter(id_product=code_to_check).exists():
            raise serializers.ValidationError(
                f"El código de producto '{code_to_check}' no está registrado en el catálogo de proveedores. Regístrelo primero."
            )
        return value

    # *** SE ELIMINÓ validate_id_account_payable ***
    # La función fue eliminada porque PrimaryKeyRelatedField ya se encarga de la validación
    # de existencia y la función manual causaba un TypeError al recibir la instancia del objeto.

    # Lógica de Actualización de Stock (Se dispara en PUT/PATCH)
    def update(self, instance, validated_data):
        """ 
        Sobreescribe la actualización para manejar la lógica de stock.
        
        NOTA: En un sistema de inventario real, la actualización de un detalle
        debería: 
        1. Deshacer el stock antiguo (restar la 'quantity' original).
        2. Aplicar el nuevo stock (sumar la nueva 'quantity').
        
        Aquí solo actualizamos la instancia, asumiendo que la lógica de 
        stock se manejará en el método 'save()' del modelo o con señales.
        """
        
        # Guardamos la cantidad anterior antes de actualizar
        old_quantity = instance.quantity
        
        # Llamamos al método update() original para actualizar los campos
        instance = super().update(instance, validated_data)
        
        new_quantity = instance.quantity
        
        # Lógica de ajuste de stock (Ejemplo simple, la lógica compleja iría aquí):
        # 
        # delta = new_quantity - old_quantity
        # product = ProductsTable.objects.get(id_product=instance.id_product.id_product)
        # product.stock_current += delta
        # product.save()
        
        return instance