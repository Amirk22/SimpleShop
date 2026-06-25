from django.urls import path
from unicodedata import category

from blog import views

urlpatterns = [
    path('',views.blog_list, name='blog_list'),
    path('<int:blog_id>',views.blog_detail, name='blog_detail'),
]