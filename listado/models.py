from django.db import models

# ==========================================================
# MODELOS DE BASE DE DATOS (Managed=False)
# ==========================================================

# Mapeo de la tabla 'supplier_table'
class SupplierTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    supplier = models.CharField(max_length=250, null=True, blank=True)
    phone_number = models.CharField(max_length=50, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    adress = models.CharField(max_length=250, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'supplier_table'

# Mapeo de la tabla 'category_table'
class CategoryTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    category = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'category_table'

# Mapeo de la tabla 'products_table'
class ProductsTable(models.Model):
    # Clave primaria es VARCHAR(100) en el esquema
    id = models.CharField(primary_key=True, max_length=100) 
    product = models.CharField(max_length=250, null=True, blank=True)
    price = models.FloatField(null=True, blank=True)
    stock = models.BigIntegerField(default=0) # Usamos BigIntegerField para int8
    id_category = models.ForeignKey(CategoryTable, on_delete=models.DO_NOTHING, db_column='id_category', null=True)
    in_stock = models.BooleanField(null=True, blank=True)
    last_supply_date = models.DateField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'products_table'

# Mapeo de las tablas de transacciones para el cálculo de stock
class AccountPayable(models.Model):
    id = models.BigAutoField(primary_key=True) 
    id_supplier = models.ForeignKey(
        SupplierTable, 
        on_delete=models.DO_NOTHING, 
        db_column='id_supplier', 
        null=True
    )
    date_pay = models.DateField(null=True, blank=True, db_column='date_pay')
    date_register = models.DateField(null=True, blank=True, db_column='date_create')
    total_amount = models.FloatField(null=True, blank=True, db_column='total')
    state = models.CharField(max_length=50, null=True, blank=True)
    id_payment_method = models.BigIntegerField(null=True, blank=True)
    quantity_product = models.BigIntegerField(null=True, blank=True)
    description = models.CharField(max_length=250, null=True, blank=True)
    class Meta:
        managed = False
        db_table = 'account_payable'

class AccountPayableDetail(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_product = models.CharField(max_length=100, null=True, blank=True, db_column='id_product_code')
    # Se añade la referencia a la tabla AccountPayable
    id_account_payable = models.ForeignKey(AccountPayable, on_delete=models.DO_NOTHING, db_column='id_account_payable', null=True)
    # Importante: El nombre del campo en la BD es 'quantity'
    quantity = models.FloatField(null=True, db_column='quantity') 
    amount = models.FloatField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'account_payable_detail'

class InvoiceTable(models.Model):
    id = models.BigAutoField(primary_key=True) 

    class Meta:
        managed = False
        db_table = 'invoice_table'

class InvoiceDetail(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_product = models.CharField(max_length=100, null=True, blank=True)
    quantity = models.FloatField(null=True, blank=True)
    id_invoice = models.ForeignKey(InvoiceTable, on_delete=models.DO_NOTHING, db_column='id_invoice', null=True)

    class Meta:
        managed = False
        db_table = 'invoice_detail'


# EL MODELO PRODUCT_LIST_SUPPLIER_TABLE
class ProductListSupplierTable(models.Model):
    
    id = models.BigAutoField(primary_key=True)
    
    id_supplier = models.ForeignKey(
        'SupplierTable', 
        on_delete=models.DO_NOTHING, 
        db_column='id_supplier'
    )
    
    id_product = models.CharField(max_length=100) 
    product_name = models.CharField(max_length=100, null=True, blank=True)

    id_category = models.ForeignKey(
        'CategoryTable', 
        on_delete=models.DO_NOTHING, 
        db_column='id_category'
    )
    
    price = models.FloatField()

    class Meta:
        managed = False
        db_table = 'product_list_supplier_table'