# licencias/management/commands/generar_clave.py

from django.core.management.base import BaseCommand, CommandError
from datetime import datetime, timedelta, timezone
import jwt
import os

# Importamos cryptography para leer la clave privada
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend

# --- CONFIGURACIÓN DE RUTAS ---
# AJUSTA ESTA RUTA: La clave privada debe estar fuera del código si es posible.
# Aquí se asume que la has movido a un lugar seguro en tu servidor de gestión.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Cambia esta ruta a la ubicación REAL y segura de tu clave privada

PRIVATE_KEY_PATH = os.path.join(BASE_DIR, 
                                r'../../../../my_private.pem')  # Ajusta según tu estructura de carpetas

class Command(BaseCommand):
    help = 'Genera una nueva clave de producto (JWT) para un cliente.'

    def add_arguments(self, parser):
        parser.add_argument('hardware_id', type=str, help='El ID de hardware único del cliente (p. ej., AABB-CCDD-EEFF).')
        parser.add_argument('--meses', type=int, default=12, help='Duración de la licencia en meses.')

    def handle(self, *args, **options):
        hardware_id = options['hardware_id']
        duracion_meses = options['meses']
        
        # 1. Cargar la clave privada
        try:
            with open(PRIVATE_KEY_PATH, "rb") as f:
                # Si usaste una contraseña, necesitarás pasarla aquí:
                private_key = serialization.load_pem_private_key(
                    f.read(),
                    password=None, # Cambiar si la clave tiene contraseña
                    backend=default_backend()
                )
        except FileNotFoundError:
            raise CommandError(f"Error: Clave privada no encontrada en {PRIVATE_KEY_PATH}")
        except Exception as e:
             raise CommandError(f"Error al cargar la clave privada: {e}")


        ahora = datetime.now(timezone.utc)
        vencimiento = ahora + timedelta(days=30 * duracion_meses)

        # 2. Definir el Payload del JWT
        payload = {
            'iat': int(ahora.timestamp()),  # Issued At
            'exp': int(vencimiento.timestamp()), # Expiration Time (Unix Timestamp)
            'sub': hardware_id,             # Subject: Vincula la clave a este hardware
            # Puedes añadir más campos, p. ej.: 'user': 123, 'level': 'PRO'
        }

        # 3. Firmar el JWT
        # jwt.encode espera bytes para la clave
        clave_producto = jwt.encode(
            payload,
            key=private_key, 
            algorithm='RS256'
        )

        self.stdout.write(self.style.SUCCESS('--- Clave de Producto Generada Exitosamente ---'))
        self.stdout.write(f"Hardware ID: {hardware_id}")
        self.stdout.write(f"Vencimiento: {vencimiento.date()}")
        self.stdout.write(self.style.NOTICE(f"\nCLAVE DE PRODUCTO (JWT):\n{clave_producto}\n"))