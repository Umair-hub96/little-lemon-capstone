from django.shortcuts import render
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Booking, Menu
from .serializers import BookingSerializer, MenuSerializer


# ---------- Static / HTML pages ----------
def index(request):
    return render(request, "index.html")


def menu_page(request):
    return render(request, "menu.html", {"menu": Menu.objects.all()})


def about(request):
    return render(request, "about.html")


# ---------- API ----------
class MenuItemsView(generics.ListCreateAPIView):
    """GET list of menu items (public); POST creates one (needs token)."""
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class BookingViewSet(viewsets.ModelViewSet):
    """Full CRUD for table bookings. Requires an auth token."""
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
