import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

from django.core.wsgi import get_wsgi_application

_django_app = get_wsgi_application()


def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    for prefix in ("/api/index", "api/index"):
        if path == prefix:
            environ["PATH_INFO"] = "/"
            break
        if path.startswith(prefix + "/"):
            environ["PATH_INFO"] = path[len(prefix) :]
            break
    return _django_app(environ, start_response)