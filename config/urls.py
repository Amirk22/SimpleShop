"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path ,include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    # Core Pages
    path('', include('core.urls')),

    # # User Accounts
    path('accounts/', include('accounts.urls')),

    # Products & Categories
    path('products/', include('products.urls')),

    # Blog
    path('blog/', include('blog.urls')),

    # contact_us
    path('contact_us/', include('contact_us.urls')),

    # search
    path('search/', include('search.urls')),

    # Cart
    path('cart/', include('cart.urls')),



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
