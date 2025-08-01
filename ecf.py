Create create branchCreate create branchCreate create branch

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gitlearn.settings')

application = get_wsgi_application()
ecf.py