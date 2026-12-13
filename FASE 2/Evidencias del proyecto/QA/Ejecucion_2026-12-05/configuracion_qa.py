"""Configuración exclusiva de QA; requiere el socket de una instancia temporal."""
import os
from pathlib import Path
from unittest.mock import patch

socket = Path(os.environ["SIGRI_QA_SOCKET"])
if not socket.is_absolute() or not str(socket).startswith("/private/tmp/sigri-qa-"):
    raise RuntimeError("QA exige un socket bajo /private/tmp/sigri-qa-.")
if not socket.is_socket():
    raise RuntimeError("La instancia MySQL temporal no está iniciada.")

# No cargar .env ni reutilizar credenciales de la aplicación desplegada.
os.environ.update({
    "DJANGO_SECRET_KEY": "sigri-qa-exclusivamente-datos-ficticios",
    "DB_NAME": "sigri_qa", "DB_USER": "root", "DB_PASSWORD": "",
    "DB_HOST": str(socket), "DB_PORT": "",
    "GOOGLE_CLIENT_ID": "qa-sin-google-real",
    "GOOGLE_CLIENT_SECRET": "qa-sin-google-real",
    "DEBUG": "False", "BACKUP_WORKER_ID": "",
})
with patch("dotenv.load_dotenv"):
    from config.settings import *  # noqa: F403

DATABASES = {"default": {
    "ENGINE": "django.db.backends.mysql", "NAME": "sigri_qa",
    "USER": "root", "PASSWORD": "", "HOST": str(socket), "PORT": "",
    "ATOMIC_REQUESTS": True,
    "OPTIONS": {"charset": "utf8mb4"},
    "TEST": {"NAME": "test_sigri_qa", "CHARSET": "utf8mb4"},
}}
ALLOWED_HOSTS = ["testserver", "localhost", "127.0.0.1"]
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
BACKUP_ROOT = socket.parent / "respaldos"
BACKUP_KEY_FILE = socket.parent / "claves" / "backup.key"
MEDIA_ROOT = socket.parent / "media"
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
