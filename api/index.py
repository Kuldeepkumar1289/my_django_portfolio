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
    script_name = environ.get("SCRIPT_NAME", "")
    if script_name.rstrip("/") in ("/api/index", "api/index"):
        environ["SCRIPT_NAME"] = ""

    path = environ.get("PATH_INFO", "/")
    for prefix in ("/api/index", "api/index"):
        if path == prefix:
            path = "/"
            break
        if path.startswith(prefix + "/"):
            path = path[len(prefix) :]
            break

    environ["PATH_INFO"] = path or "/"
    return _django_app(environ, start_response)
