"""Ejecutar desde la raíz: .venv/bin/python '<ruta de este archivo>'."""
import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

RAIZ = Path.cwd()
assert (RAIZ / 'manage.py').is_file(), 'Ejecute desde la raíz del repositorio.'
sys.path.insert(0, str(RAIZ))
SALIDA = Path(__file__).resolve().parent
os.environ.update({
    'DJANGO_SETTINGS_MODULE': 'config.settings',
    'DJANGO_SECRET_KEY': 'qa-trazabilidad-solo-datos-ficticios-no-produccion',
    'DB_NAME': 'no-utilizar', 'DB_USER': 'no-utilizar', 'DB_PASSWORD': 'no-utilizar',
    'DB_HOST': 'no-utilizar', 'DB_PORT': '0',
    'GOOGLE_CLIENT_ID': 'qa-sin-google-real', 'GOOGLE_CLIENT_SECRET': 'qa-sin-google-real',
    'DEBUG': 'False', 'BACKUP_WORKER_ID': '',
})
import django
from django.conf import settings

with tempfile.TemporaryDirectory(prefix='sigri-trazabilidad-') as temporal:
    with patch('dotenv.load_dotenv'):
        settings.DATABASES = {'default': {
            'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:', 'ATOMIC_REQUESTS': True,
        }}
        settings.ALLOWED_HOSTS = ['testserver', 'localhost', '127.0.0.1']
        settings.EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'
        settings.MEDIA_ROOT = Path(temporal) / 'media'
        settings.BACKUP_ROOT = Path(temporal) / 'respaldos'
        settings.BACKUP_KEY_FILE = Path(temporal) / 'claves' / 'backup.key'
        django.setup()
    assert settings.DATABASES['default']['ENGINE'] == 'django.db.backends.sqlite3'
    assert settings.DATABASES['default']['ATOMIC_REQUESTS'] is True
    registros = {}

    class Resultado(unittest.TextTestResult):
        def startTest(self, test):
            registros[test.id()] = {'id': test.id(), 'resultado': 'INICIADA'}
            super().startTest(test)

        def addSuccess(self, test):
            registros[test.id()]['resultado'] = 'APROBADA'
            super().addSuccess(test)

        def addFailure(self, test, err):
            registros[test.id()].update(resultado='FALLO', detalle=self._exc_info_to_string(err, test))
            super().addFailure(test, err)

        def addError(self, test, err):
            registros[test.id()].update(resultado='ERROR', detalle=self._exc_info_to_string(err, test))
            super().addError(test, err)

        def addSkip(self, test, reason):
            registros[test.id()].update(resultado='OMITIDA', detalle=reason)
            super().addSkip(test, reason)

        def addSubTest(self, test, subtest, err):
            if err is not None:
                registros[test.id()].update(resultado='FALLO', detalle=self._exc_info_to_string(err, test))
            super().addSubTest(test, subtest, err)

    from django.test.runner import DiscoverRunner
    class Ejecutor(DiscoverRunner):
        def get_resultclass(self):
            return Resultado

    inicio = datetime.now(ZoneInfo('America/Santiago')).isoformat()
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    archivos = [p for carpeta in ('core', 'usuarios', 'inventario', 'farmacia', 'requerimientos', 'config')
                for p in (RAIZ / carpeta).glob('*test*.py')]
    hashes = {str(p.relative_to(RAIZ)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(archivos)}
    fallos = Ejecutor(verbosity=2).run_tests([])
    conteos = {estado: sum(r['resultado'] == estado for r in registros.values())
               for estado in ('APROBADA', 'FALLO', 'ERROR', 'OMITIDA')}
    assert all(r['resultado'] != 'INICIADA' for r in registros.values())
    datos = {'inicio_chile': inicio, 'fin_chile': datetime.now(ZoneInfo('America/Santiago')).isoformat(),
             'revision_base': revision, 'cambios_locales_de_prueba': ['core/test_trazabilidad.py'],
             'python': platform.python_version(), 'django': django.get_version(),
             'base': 'SQLite en memoria, aislada; ATOMIC_REQUESTS=True',
             'credenciales_reales': False, 'vps_modificado': False,
             'limitacion': 'No valida concurrencia ni bloqueos de filas de MySQL; no valida Google OAuth real ni aceptación de usuarios.',
             'total': len(registros), 'conteos': conteos,
             'sha256_pruebas': hashes, 'pruebas': list(registros.values())}
    (SALIDA / 'Resultados.json').write_text(json.dumps(datos, ensure_ascii=False, indent=2) + '\n')
    (SALIDA / 'Resultados_por_prueba.txt').write_text('\n'.join(
        r['resultado'] + ' ' + r['id'] for r in registros.values()) + '\n')
    print('RESUMEN_TRAZABILIDAD', json.dumps(conteos), 'TOTAL', len(registros))
    raise SystemExit(bool(fallos))
