from rest_framework.routers import DefaultRouter
from .views import MessageViewSet, RoomViewSet, home, room
from django.urls import path, include

router = DefaultRouter()
router.register(r"messages", MessageViewSet, basename="message")
router.register(r"rooms", RoomViewSet, basename="room")
urlpatterns = router.urls
urlpatterns += [
    path("", home, name="home"),
    path("<str:room_name>/<str:username>/", views.room, name="room")
]