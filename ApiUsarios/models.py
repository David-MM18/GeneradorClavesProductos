from django.db import models

# Create your models here.
class UserTable(models.Model):
    """
    Modelo para la tabla de usuarios.
    """
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=150, unique=True, db_column='name')
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    superuser = models.BooleanField(default=False, db_column='is_superuser')
    id_role = models.ForeignKey('RoleTable', on_delete=models.CASCADE, db_column='id_position')

    class Meta:
        managed = False
        db_table = 'user_table'
        
    def __str__(self):
        return self.username
    
class RoleTable(models.Model):
    """
    Modelo para la tabla de roles/puestos.
    """
    id = models.AutoField(primary_key=True)
    position = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = 'position_employee'

    def __str__(self):
        return self.position