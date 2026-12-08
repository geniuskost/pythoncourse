"""Реєстрація та вхід. Користувачі зберігаються в памʼяті (без моделей і БД),
тому після перезапуску сервера треба реєструватися знову."""
from functools import wraps

from django.contrib.auth.hashers import check_password, make_password
from django.shortcuts import redirect

USERS = {}
SESSION_KEY = 'username'


def create_user(username, email, password):
    USERS[username] = {'email': email, 'password': make_password(password)}


def check_user(username, password):
    user = USERS.get(username)
    return user is not None and check_password(password, user['password'])


def log_in(request, username):
    request.session.cycle_key()
    request.session[SESSION_KEY] = username


def log_out(request):
    request.session.flush()


def current_username(request):
    username = request.session.get(SESSION_KEY)
    return username if username in USERS else None


def authorized_only(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if current_username(request) is None:
            return redirect('login')
        return view(request, *args, **kwargs)

    return wrapper


def user_context(request):
    """Context processor: логін доступний у всіх шаблонах."""
    return {'username': current_username(request)}
