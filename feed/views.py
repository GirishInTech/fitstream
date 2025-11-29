from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import FitnessRecord
from .serializers import FitnessRecordSerializer
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
import dateutil.parser

User = get_user_model()

# Simple API key dictionary (for dev)
API_KEYS = {
    'devkey123': 1,   # api_key : user_id
}

@api_view(['POST'])
@permission_classes([AllowAny])   # No login needed (we will secure with API key)
def ingest(request):
    """
    Example POST JSON:
    {
        "api_key": "devkey123",
        "data_type": "steps",
        "value": 120,
        "timestamp": "2025-01-01T10:20:00Z",
        "source": "google_fit"
    }
    """

    data = request.data

    api_key = data.get("api_key")
    if api_key not in API_KEYS:
        return Response({"error": "Invalid API key"}, status=401)

    user_id = API_KEYS[api_key]
    user = User.objects.filter(id=user_id).first()

    # Parse timestamp
    ts = data.get("timestamp")
    try:
        timestamp = dateutil.parser.isoparse(ts)
    except:
        from django.utils import timezone
        timestamp = timezone.now()

    # Save to DB
    record = FitnessRecord.objects.create(
        user=user,
        data_type=data.get("data_type", "unknown"),
        value=data.get("value", 0),
        timestamp=timestamp,
        source=data.get("source", "device")
    )

    serializer = FitnessRecordSerializer(record)

    # Broadcast real-time update via WebSocket
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "fit_stream",
        {
            "type": "fitness_message",
            "message": serializer.data
        }
    )

    return Response(serializer.data, status=201)


from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required   # only admin login allowed
def live_admin_view(request):
    return render(request, "admin_stream.html")
