from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"bookings", views.BookingViewSet, basename="booking")

urlpatterns = [
    path("", views.index, name="home"),
    path("about/", views.about, name="about"),
    path("menu/", views.menu_page, name="menu"),
    path("api/menu/", views.MenuItemsView.as_view(), name="api-menu"),
    path("api/menu/<int:pk>/", views.SingleMenuItemView.as_view(), name="api-menu-item"),
    path("api/", include(router.urls)),
]
