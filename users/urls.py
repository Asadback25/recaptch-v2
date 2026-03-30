from django.urls import path
from .views import register_view, login_view, home
from django.contrib.auth.views import LogoutView



urlpatterns = [
    path('', home, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(template_name='home.html'), name='logout'),

]