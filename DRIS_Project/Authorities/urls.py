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
from . import views
from Citizens.views import register,custom_login
from django.contrib.auth import views as auth_views

app_name = 'Authorities'

urlpatterns = [
    path('', custom_login, name='login'),
    path('register/', register, name='register'),
    path('authorities/auth_dash', views.auth_dash,name='authority_dashboard'),
    path('assign_volunteer/<int:aid_id>/', views.assign_volunteer, name='assign_volunteer'),
    path('add_shelter/', views.add_shelter, name='add_shelter'),
    path('edit_shelter/<int:shelter_id>/', views.edit_shelter, name='edit_shelter'),
    path('deactivate_user/<int:user_id>/', views.deactivate_user, name='deactivate_user'),
    path('activate_user/<int:user_id>/', views.activate_user, name='activate_user'),
    path('delete_disaster/<int:disaster_id>/', views.delete_disaster, name='delete_disaster'),
    path('edit_user_role/<int:user_id>/', views.edit_user_role, name='edit_user_role'),

]
