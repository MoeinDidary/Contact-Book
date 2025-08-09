from django.urls import path

from . import views

urlpatterns = [
    path('user-panel', views.ShowEditUserProfilePage.as_view(), name='show_user_panel')
]
