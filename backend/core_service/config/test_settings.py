import os

from .settings import *


if os.getenv("TEST_DB_BACKEND") == "postgresql":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": "test_core_db",
            "USER": "solution_test_user",
            "PASSWORD": os.environ["TEST_DB_PASSWORD"],
            "HOST": "localhost",
            "PORT": "5432",
            "TEST": {"NAME": "test_core_db"},
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
    }
