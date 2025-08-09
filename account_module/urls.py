from django.urls import path
from . import views

urlpatterns = [
    path('register', views.ShowRegister.as_view(), name='show_register'),
    path('login', views.ShowLogin.as_view(), name='show_login'),
    path('logout', views.ShowLogout.as_view(), name='logout'),

]
