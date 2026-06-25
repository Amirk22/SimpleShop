from django.urls import path
from . import views
urlpatterns = [
    path('', views.ContactUSView.as_view(), name='contact_us'),
]