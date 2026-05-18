from django.db import models

# Create your models here.
class ClientTable(models.Model):
    id = models.CharField(max_length=36, primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    id_client_type = models.ForeignKey('ClientTypeTable', on_delete=models.DO_NOTHING, db_column='id_client_type', null=True)

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'client_table'
        
class ClientTypeTable(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    state = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'client_type_table'