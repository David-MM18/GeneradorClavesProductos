from rest_framework.generics import (
    ListAPIView, CreateAPIView, RetrieveAPIView,
    RetrieveUpdateDestroyAPIView # Importaciones clave para la edición
)
from rest_framework.permissions import AllowAny 
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction # Necesario para operaciones atómicas

# Importación de todos los modelos utilizados
from .models import (
    ProductsTable, ProductListSupplierTable, 
    AccountPayableDetail, AccountPayable # Asegurado que AccountPayable esté aquí
)
# Importación de todos los serializadores utilizados
from .serializers import (
    ProductSerializer, ProductListSupplierSerializer,
    ProductCreationSerializer, AccountPayableDetailSerializer,
    AccountPayableSerializer 
)


# ==========================================================
# VISTAS DE LECTURA (GET) - Inventario principal
# ==========================================================
class ProductListView(ListAPIView):
    """
    Vista que lista todos los productos del inventario principal (products_table).
    (GET /lista/productos/lista/)
    """
    queryset = ProductsTable.objects.all().select_related('id_category') 
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

class ProductDetailAPIView(RetrieveAPIView):
    """
    Vista que recupera un solo producto por su ID. (GET /lista/productos/<id>/)
    """
    queryset = ProductsTable.objects.all().select_related('id_category')
    serializer_class = ProductSerializer
    lookup_field = 'id'


# ==========================================================
# 1. VISTA DE CREACIÓN - Catálogo del Proveedor
# ==========================================================
class ProductListSupplierCreateView(CreateAPIView):
    """Crea un nuevo registro en el catálogo del proveedor (product_list_supplier_table)."""
    queryset = ProductListSupplierTable.objects.all()
    serializer_class = ProductListSupplierSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(
                {"message": "Registro de producto de proveedor creado exitosamente.", "data": serializer.data}, 
                status=status.HTTP_201_CREATED, 
                headers=headers
            )
            
        except Exception as e:
            return Response(
                {"error": f"Error al crear el registro: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

# ==========================================================
# 2. VISTA DE CREACIÓN - Catalogación al Inventario Principal
# ==========================================================
class ProductCreateView(CreateAPIView): 
    """
    Crea un nuevo producto en la tabla 'products_table' y calcula el stock.
    """
    queryset = ProductsTable.objects.all()
    serializer_class = ProductCreationSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            self.perform_create(serializer)
            
            headers = self.get_success_headers(serializer.data)
            return Response(
                {"message": "Producto catalogado exitosamente en el inventario.", "data": serializer.data}, 
                status=status.HTTP_201_CREATED, 
                headers=headers
            )
        except Exception as e:
            return Response(
                {"error": f"Error en la catalogación: {str(e)}"}, 
                status=status.HTTP_400_BAD_REQUEST 
            )


# ----------------------------------------------------------------------
# VISTAS DE COMPRAS
# ----------------------------------------------------------------------

# VISTA 1: Crear el Encabezado de la Factura (AccountPayable) (POST /lista/compras/crear/)
class AccountPayableCreateView(CreateAPIView):
    """
    Crea el registro principal de la transacción de compra (Encabezado/Factura).
    """
    queryset = AccountPayable.objects.all()
    serializer_class = AccountPayableSerializer
    permission_classes = [AllowAny]

# VISTA 1.1: OBTENER/EDITAR/ELIMINAR el ENCABEZADO por su ID
class AccountPayableRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    """
    Permite obtener (GET), actualizar (PUT/PATCH) o eliminar (DELETE)
    una factura de compra (Encabezado) por su ID.
    """
    queryset = AccountPayable.objects.all()
    serializer_class = AccountPayableSerializer
    lookup_field = 'pk' 


# VISTA 2: Registrar los Detalles de la Compra (AccountPayableDetail) (POST /lista/compras/registrar/)
class AccountPayableDetailCreateView(CreateAPIView):
    """
    Registra los detalles de la compra (productos, cantidad) asociados a un
    encabezado (AccountPayable) existente. Soporta la creación de múltiples detalles.
    """
    queryset = AccountPayableDetail.objects.all()
    serializer_class = AccountPayableDetailSerializer
    permission_classes = [AllowAny]
    
    def get_serializer(self, *args, **kwargs):
        """
        Detecta si se envió una lista (array JSON) y activa many=True.
        """
        if isinstance(self.request.data, list):
            kwargs['many'] = True
        return super().get_serializer(*args, **kwargs)

    def create(self, request, *args, **kwargs):
        is_many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data) # Usa get_serializer para detectar 'many'
        serializer.is_valid(raise_exception=True)
        
        with transaction.atomic():
            self.perform_create(serializer)
        
        headers = self.get_success_headers(serializer.data)
        
        message = "Detalles de compra registrados exitosamente."
        if not is_many:
            message = "Compra de producto registrada exitosamente."
            
        return Response(
            {"message": message, "data": serializer.data}, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )


# VISTA 2.1: OBTENER/EDITAR/ELIMINAR un DETALLE de compra por su ID
class AccountPayableDetailRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    """
    Permite obtener (GET), actualizar (PUT/PATCH) o eliminar (DELETE)
    un detalle de producto de una compra por su ID.
    
    MAPEADO A: path('compras/detalle/<int:pk>/', ...)
    """
    # El queryset define qué objetos podemos operar.
    queryset = AccountPayableDetail.objects.all()
    
    # El serializador define la estructura de los datos.
    serializer_class = AccountPayableDetailSerializer
    
    # Indica que el ID a buscar en la URL es el ID primario (pk) del detalle.
    lookup_field = 'pk'
    permission_classes = [AllowAny]