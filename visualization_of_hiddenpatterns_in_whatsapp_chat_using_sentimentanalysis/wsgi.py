"""
WSGI config for visualization_of_hiddenpatterns_in_whatsapp_chat_using_sentimentanalysis project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'visualization_of_hiddenpatterns_in_whatsapp_chat_using_sentimentanalysis.settings')

application = get_wsgi_application()
