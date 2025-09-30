"""smart_health URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),

    #------------------PUBLIC--------------------
    path('index2',views.index2),
    path('',views.index),
    path('login',views.login),
    path('registration',views.registration),

    #------------------ADMIN--------------------
    path('admin_home',views.admin_home),
    path('admin_manage_health_std',views.admin_manage_health_std),
    path('admin_edit_health_std/<id>',views.admin_edit_health_std),
    path('admin_delete_health_std/<id>',views.admin_delete_health_std),
    path('admin_manage_tips',views.admin_manage_tips),
    path('admin_edit_health_tips/<id>',views.admin_edit_health_tips),
    path('admin_delete_health_tips/<id>',views.admin_delete_health_tips),
    path('admin_view_health_metrics/<id>',views.admin_view_health_metrics),
    path('admin_view_activity_data/<id>',views.admin_view_activity_data),
    path('admin_view_medication/<id>',views.admin_view_medication),
    path('admin_view_medical_reports/<id>',views.admin_view_medical_reports),
    path('admin_view_user',views.admin_view_user),
    path('admin_view_analitics/<id>',views.admin_view_analitics),

    #------------------USER--------------------------
    path('user_home',views.user_home),
    path('user_health_matrics',views.user_health_matrics),
    path('user_activity',views.user_activity),
    path('user_medical_records',views.user_medical_records),
    path('user_medication',views.user_medication),
    path('admin_edit_medication/<id>',views.admin_edit_medication),
    path('admin_delete_medication/<id>',views.admin_delete_medication),
    path('user_view_tips',views.user_view_tips),
    path('user_view_analitics',views.user_view_analitics),
    path('user_view_profile',views.user_view_profile),
    path('user_edit_profile',views.user_edit_profile),
]
