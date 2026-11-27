LITTLE LEMON - Back-End Developer Capstone
==========================================

PAGES (static HTML served by Django)
/                      Home page
/about/                About page
/menu/                 Menu page (reads from database)

API PATHS TO TEST (use Insomnia)
/api/menu/             GET (public) list menu items, POST (token) create item
/api/menu/1/           GET / PUT / PATCH / DELETE a single menu item
/api/bookings/         GET list, POST create booking   (token required)
/api/bookings/1/       GET / PUT / PATCH / DELETE one booking (token required)
/auth/users/           POST  {"username": "...", "password": "..."}  -> registration
/auth/token/login/     POST  {"username": "...", "password": "..."}  -> returns auth_token
/auth/token/logout/    POST  (token required)
/auth/users/me/        GET current user (token required)
/admin/                Django admin

HOW TO AUTHENTICATE IN INSOMNIA
1. POST /auth/users/ to register.
2. POST /auth/token/login/ and copy "auth_token" from the response.
3. For protected requests add header:   Authorization: Token <auth_token>

Example booking body (POST /api/bookings/):
{"name": "Ali", "no_of_guests": 4, "booking_date": "2026-12-05T20:00:00Z"}

SETUP
1. Create a MySQL database:   CREATE DATABASE littlelemon;
2. Edit DATABASES in littlelemon/settings.py (USER / PASSWORD / HOST)
   or set env vars DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT.
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py createsuperuser   (optional, for /admin/)
6. python manage.py runserver

RUN UNIT TESTS
python manage.py test
(Needs MySQL user with permission to create a test database.
 Quick check without MySQL:  USE_SQLITE=1 python manage.py test)
