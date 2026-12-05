import os
import runpy
from pathlib import Path
from unittest.mock import patch

from django.test import SimpleTestCase


class CookiesSegurasTests(SimpleTestCase):
    def test_cookies_segun_entorno(self):
        for debug, secure in ((None, True), ("False", True), ("True", False)):
            with self.subTest(DEBUG=debug):
                entorno = {
                    "DJANGO_SECRET_KEY": "solo-pruebas",
                    "DB_NAME": "pruebas",
                    "DB_USER": "pruebas",
                    "DB_PASSWORD": "solo-pruebas",
                    "GOOGLE_CLIENT_ID": "solo-pruebas",
                    "GOOGLE_CLIENT_SECRET": "solo-pruebas",
                }
                if debug is not None:
                    entorno["DEBUG"] = debug
                with patch.dict(os.environ, entorno, clear=True), patch("dotenv.load_dotenv"):
                    config = runpy.run_path(str(Path(__file__).with_name("settings.py")))
                self.assertEqual(config.get("SESSION_COOKIE_SECURE", False), secure)
                self.assertEqual(config.get("CSRF_COOKIE_SECURE", False), secure)
