from .models import (
    User, Booking, Listing
)
from .serializers import (
    UserSerializer, BookingSerializer, ListingSerializer
)

from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions


class UserModelViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class ListingModelViewSet(ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer


class BookingModelViewSet(ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
