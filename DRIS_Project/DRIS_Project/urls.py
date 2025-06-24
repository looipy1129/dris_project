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
from Citizens.views import register,custom_login,citizen_dash,report_disaster,request_aid
from Authorities.views import auth_dash,assign_volunteer,add_shelter,edit_shelter,deactivate_user,activate_user,delete_disaster,edit_user_role
from Volunteers.views import volunteer_dash,register_availability,complete_task
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', custom_login, name='login'),
    path('login/', custom_login, name='login'),
    path('register/', register, name='register'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('citizens/', include(('Citizens.urls','Citizens'),namespace='Citizens')),
    path('citizens/citizen_dash', citizen_dash, name='citizen_dashboard'),
    path('citizens/report/', report_disaster, name='report_disaster'),
    path('citizens/aid-request/', request_aid, name='request_aid'),
    path('authorities/', include(('Authorities.urls','Authorities'),namespace='Authorities')),
    path('authorities/add_shelter/', add_shelter, name='add_shelter'),
    path('authorities/edit_shelter/<int:shelter_id>/', edit_shelter, name='edit_shelter'),
    path('deactivate_user/<int:user_id>/', deactivate_user, name='deactivate_user'),
    path('activate_user/<int:user_id>/', activate_user, name='activate_user'),
    path('edit_user_role/<int:user_id>/', edit_user_role, name='edit_user_role'),
    path('authorities/auth_dash', auth_dash, name='authority_dashboard'),
    path('authorities/assign_volunteer/<int:aid_id>/', assign_volunteer, name='assign_volunteer'),
    path('delete_disaster/<int:disaster_id>/', delete_disaster, name='delete_disaster'),
    path('volunteers/', include(('Volunteers.urls','Volunteers'),namespace='Volunteers')),
    path('volunteers/volunteer_dash', volunteer_dash, name='volunteer_dashboard'),
    path('volunteers/register/', register_availability, name='register_availability'),
    path('volunteers/complete/<int:task_id>/', complete_task, name='complete_task'),

]
