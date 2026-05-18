from django.urls import path
from .views import (
    ProductListView, 
    ProductCreateView, 
    ProductListSupplierCreateView,
    AccountPayableCreateView, 
    AccountPayableDetailCreateView,
    ProductDetailAPIView ,
    AccountPayableRetrieveUpdateDestroyView,
    AccountPayableDetailRetrieveUpdateDestroyView,
)


# Api para registro de compras de productos a proveedores 

urlpatterns = [
    # Rutas para Productos
    path('productos/lista/', ProductListView.as_view(), name='product-list'),
    path('productos/<str:id>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('productos/catalogar/', ProductCreateView.as_view(), name='product-catalog-create'),
    
    # Rutas para Catálogo de Proveedores
    path('productos/crear/', ProductListSupplierCreateView.as_view(), name='product-supplier-create'),
    
    # Rutas para Compras
    # RUTA NUEVA: Crea el encabezado de la factura (AccountPayable)
    path('compras/crear/', AccountPayableCreateView.as_view(), name='account-payable-create'), 
    # RUTA existente: Registra el detalle de la compra (AccountPayableDetail)
    path('compras/registrar/', AccountPayableDetailCreateView.as_view(), name='account-payable-detail-create'),
    
    # Ruta para editar pedidos
    path('compras/<int:pk>/', AccountPayableRetrieveUpdateDestroyView.as_view(), name='compra-editar'),
    path('compras/detalle/<int:pk>/', AccountPayableDetailRetrieveUpdateDestroyView.as_view(), name='compra-detalle-editar'),
]