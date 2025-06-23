# Looi Pei Yi 24071719
"""
URL configuration for DRIS_Project project.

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
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
app_name='Citizens'

urlpatterns = [
    path('', views.custom_login, name='login'),
    path('register/', views.register, name='register'),
    path('citizens/citizen_dash', views.citizen_dash, name='citizen_dashboard'),
    path('citizens/report/', views.report_disaster, name='report_disaster'),
    path('citizens/aid-request/', views.request_aid, name='request_aid'),
]
