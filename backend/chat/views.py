from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view, action
from .models import Message, Room
from .serializers import MessageSerializer, RoomSerializer
from rest_framework import viewsets


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

    def get_queryset(self):
        room_name = self.request.query_params.get('room')
        if room_name:
            return self.queryset.filter(room_name=room_name)
        return self.queryset

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

    @action(detail=False, methods=['get'])
    def by_user(self, request):
        username = request.query_params.get('username')
        if not username:
            return Response({"error": "username is required"}, status=400)
        rooms = Room.objects.filter(created_by=username)
        serializer = self.get_serializer(rooms, many=True)
        return Response(serializer.data)

def home(request):
    return render(request, "chat/index.html")

def room(request, room_name, username):
    return render(request, "chat/room.html", {
        "room_name": room_name,
        "username": username
    }

    )
