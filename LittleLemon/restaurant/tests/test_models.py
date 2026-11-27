from datetime import datetime, timezone
from decimal import Decimal

from django.test import TestCase

from restaurant.models import Booking, Menu


class MenuModelTest(TestCase):
    def test_str(self):
        item = Menu.objects.create(title="IceCream", price=Decimal("80.00"), inventory=100)
        self.assertEqual(str(item), "IceCream : 80.00")


class BookingModelTest(TestCase):
    def test_create_booking(self):
        when = datetime(2026, 12, 1, 19, 30, tzinfo=timezone.utc)
        b = Booking.objects.create(name="Ali", no_of_guests=4, booking_date=when)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(str(b), "Ali - 2026-12-01 19:30")
