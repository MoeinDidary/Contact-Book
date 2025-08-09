from django.urls import path
from . import views

urlpatterns = [
    path('contact-add', views.ShowContactForm.as_view(), name='show_contact_add'),
    path('contact-list', views.ShowContactList.as_view(), name='show_contact-list'),

]
