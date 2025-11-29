import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
import feed.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitstream.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter(
        feed.routing.websocket_urlpatterns
    ),
})
