"""
WSGI config for projetofinal project.

It exposes the WSGI callable as a module-level variable named ``application``.
"""

import os
import tempfile
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projetofinal.settings')

application = get_wsgi_application()
app = application

if os.environ.get('VERCEL'):
    db_path = Path(tempfile.gettempdir()) / 'db.sqlite3'
    if not db_path.exists():
        from django.core.management import call_command

        call_command('migrate', verbosity=0, interactive=False)
        call_command('loaddata', 'produtos_iniciais', verbosity=0)

        admin_user = os.environ.get('ADMIN_USERNAME')
        admin_pass = os.environ.get('ADMIN_PASSWORD')
        if admin_user and admin_pass:
            from django.contrib.auth import get_user_model

            User = get_user_model()
            if not User.objects.filter(username=admin_user).exists():
                User.objects.create_superuser(admin_user, '', admin_pass)
