from .views import (
  UserModelViewSet,
  BookingModelViewSet,
  ListingModelViewSet
)

from django.urls import path, include
from rest_framework import routers 
from rest_framework_nested.routers import NestedDefaultRouter

router = routers.DefaultRouter()
router.register('users', UserModelViewSet, basename="users")

nested_router = NestedDefaultRouter(
    router, 'users', lookup='users')
nested_router.register('bookings', BookingModelViewSet, basename='bookings')
nested_router.register('listings', ListingModelViewSet, basename='listings')

urlpatterns = [
  path('', include(router.urls)),
  path('', include(nested_router.urls)),
]