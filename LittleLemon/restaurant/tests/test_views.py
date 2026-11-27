from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from restaurant.models import Booking, Menu
from restaurant.serializers import MenuSerializer


class HtmlPagesTest(TestCase):
    def test_home_page(self):
        r = self.client.get(reverse("home"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Welcome to Little Lemon")

    def test_menu_page_lists_items(self):
        Menu.objects.create(title="Greek Salad", price=Decimal("12.50"), inventory=10)
        r = self.client.get(reverse("menu"))
        self.assertContains(r, "Greek Salad")


class MenuApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        Menu.objects.create(title="IceCream", price=Decimal("80.00"), inventory=100)
        Menu.objects.create(title="Pasta", price=Decimal("15.00"), inventory=50)

    def test_list_is_public_and_matches_serializer(self):
        r = self.client.get("/api/menu/")
        self.assertEqual(r.status_code, 200)
        expected = MenuSerializer(Menu.objects.all(), many=True).data
        self.assertEqual(r.json(), expected)

    def test_create_requires_auth(self):
        r = self.client.post("/api/menu/", {"title": "Soup", "price": "5.00", "inventory": 3})
        self.assertEqual(r.status_code, 401)


class BookingApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        user = User.objects.create_user("tester", password="Str0ng-pass!")
        self.token = Token.objects.create(user=user)

    def auth(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")

    def test_bookings_need_token(self):
        self.assertEqual(self.client.get("/api/bookings/").status_code, 401)

    def test_booking_crud(self):
        self.auth()
        payload = {"name": "Sara", "no_of_guests": 2, "booking_date": "2026-12-05T20:00:00Z"}
        r = self.client.post("/api/bookings/", payload, format="json")
        self.assertEqual(r.status_code, 201)
        pk = r.json()["id"]
        self.assertEqual(Booking.objects.count(), 1)

        r = self.client.get("/api/bookings/")
        self.assertEqual(len(r.json()), 1)

        r = self.client.put(f"/api/bookings/{pk}/", {**payload, "no_of_guests": 6}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Booking.objects.get(pk=pk).no_of_guests, 6)

        r = self.client.delete(f"/api/bookings/{pk}/")
        self.assertEqual(r.status_code, 204)
        self.assertEqual(Booking.objects.count(), 0)


class AuthFlowTest(TestCase):
    def test_register_and_get_token(self):
        c = APIClient()
        r = c.post("/auth/users/", {"username": "newuser", "password": "Str0ng-pass!"}, format="json")
        self.assertEqual(r.status_code, 201)
        r = c.post("/auth/token/login/", {"username": "newuser", "password": "Str0ng-pass!"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertIn("auth_token", r.json())
