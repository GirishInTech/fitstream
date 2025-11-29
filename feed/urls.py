from django.urls import path
from . import views

urlpatterns = [
    path('api/ingest/', views.ingest, name='ingest'),
    path('live/', views.live_admin_view, name='live-admin'),
]
