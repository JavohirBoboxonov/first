from django.urls import path
from .views import *
urlpatterns = [
    path('', SignUpView.as_view(), name='register'),
    path('signin/', LoginView.as_view(), name='Signin'),
    path('logout/', LogoutView.as_view(), name='Logout')
]