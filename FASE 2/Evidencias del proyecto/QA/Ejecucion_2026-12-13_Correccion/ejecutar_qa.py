"""Suite y cobertura contra el MySQL temporal validado por configuracion_qa."""
import hashlib
import io
import json
import os
import platform
import subprocess
import sys
import unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import coverage

RAIZ = Path.cwd()
assert (RAIZ / 'manage.py').is_file(), 'Ejecute desde la raíz del proyecto.'
SALIDA = Path(__file__).resolve().parent
sys.path[:0] = [str(SALIDA), str(RAIZ)]
os.environ['DJANGO_SETTINGS_MODULE'] = 'configuracion_qa'
# configuracion_qa rechaza sockets que no sean privados y temporales; no carga .env.
import configuracion_qa
import MySQLdb
base = MySQLdb.connect(unix_socket=str(configuracion_qa.socket), user='root', connect_timeout=5)
try:
    with base.cursor() as cursor:
        cursor.execute('SELECT VERSION()')
        version_mysql = cursor.fetchone()[0]
finally:
    base.close()

medicion = coverage.Coverage(
    data_file=str(SALIDA / '.coverage'),
    source=['usuarios', 'requerimientos', 'inventario', 'farmacia', 'organizacion', 'core', 'config'],
    omit=['*/migrations/*', '*/tests.py', '*/test_*.py', '*/tests/*', '*/js_tests/*'],
)
medicion.start()
import django
django.setup()
from django.db import connection
from django.test.runner import DiscoverRunner
assert connection.vendor == 'mysql'
assert connection.settings_dict['HOST'] == str(configuracion_qa.socket)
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

class Ejecutor(DiscoverRunner):
    def get_resultclass(self):
        return Resultado

inicio = datetime.now(ZoneInfo('America/Santiago')).isoformat()
revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
fallos = Ejecutor(verbosity=2).run_tests([])
medicion.stop()
medicion.save()
reporte = io.StringIO()
porcentaje = medicion.report(file=reporte)
(SALIDA / 'Cobertura.txt').write_text(reporte.getvalue())
medicion.json_report(outfile=str(SALIDA / 'Cobertura.json'))
medicion.xml_report(outfile=str(SALIDA / 'Cobertura.xml'))
conteos = {estado: sum(r['resultado'] == estado for r in registros.values())
           for estado in ('APROBADA', 'FALLO', 'ERROR', 'OMITIDA')}
assert all(r['resultado'] != 'INICIADA' for r in registros.values())
hashes = {}
for carpeta in ('usuarios', 'requerimientos', 'inventario', 'farmacia', 'organizacion', 'core', 'config'):
    for archivo in sorted((RAIZ / carpeta).rglob('*.py')):
        hashes[str(archivo.relative_to(RAIZ))] = hashlib.sha256(archivo.read_bytes()).hexdigest()
original = (RAIZ / 'FASE 2/Evidencias del proyecto/QA/Ejecucion_2026-12-05/Resumen_QA.txt').read_text()
ids_originales = []
for linea in original.splitlines():
    if linea.startswith('test_') and '(' in linea:
        ids_originales.append(linea.split('(', 1)[1].rstrip(')'))
assert len(ids_originales) == 11
assert all(t in registros for t in ids_originales)
evidencia = {
    'inicio_chile': inicio, 'fin_chile': datetime.now(ZoneInfo('America/Santiago')).isoformat(),
    'revision_base': revision, 'estado_fuentes': 'Commit base más correcciones locales identificadas por SHA-256.',
    'python': platform.python_version(), 'django': django.get_version(), 'coverage': coverage.__version__,
    'mysql': version_mysql, 'motor': 'MySQL temporal, socket privado, TCP deshabilitado',
    'base_pruebas': 'test_sigri_qa', 'env_real_cargado': False, 'vps_modificado': False,
    'total': len(registros), 'conteos': conteos, 'codigo_salida': int(bool(fallos)),
    'cobertura_sentencias': porcentaje, 'hashes_fuentes_python': hashes,
    'errores_historicos': [registros[t] for t in ids_originales], 'pruebas': list(registros.values()),
}
(SALIDA / 'Entorno_y_resultado.json').write_text(json.dumps(evidencia, ensure_ascii=False, indent=2)+'\n')
(SALIDA / 'Resultados_por_prueba.txt').write_text('\n'.join(r['resultado']+' '+r['id'] for r in registros.values())+'\n')
print('QA_RESUMEN', json.dumps(conteos), 'TOTAL', len(registros), 'COBERTURA', round(porcentaje, 2))
raise SystemExit(bool(fallos))
