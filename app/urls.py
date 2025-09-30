"""campus_assistance URL Configuration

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
    path('',views.index),
    path('login/',views.login),

    #------------------ADMIN--------------------
    path('admin_home',views.admin_home),
    path('admin_manage_notification',views.admin_manage_notification),
    path('admin_edit_notification/<id>',views.admin_edit_notification),
    path('admin_delete_notification/<id>',views.admin_delete_notification),
    path('admin_manage_department',views.admin_manage_department),
    path('admin_edit_department/<id>',views.admin_edit_department),
    path('admin_delete_department/<id>',views.admin_delete_department),
    path('admin_manage_course',views.admin_manage_course),
    path('admin_edit_course/<id>',views.admin_edit_course),
    path('admin_delete_course/<id>',views.admin_delete_course), 
    path('admin_manage_hall',views.admin_manage_hall), 
    path('admin_edit_hall/<id>',views.admin_edit_hall),
    path('admin_delete_hall/<id>',views.admin_delete_hall),
    path('admin_manage_teacher',views.admin_manage_teacher),
    path('admin_edit_teacher/<id>',views.admin_edit_teacher),
    path('admin_delete_teacher/<id>',views.admin_delete_teacher), 
    path('admin_manage_student',views.admin_manage_student),
    path('admin_edit_student/<id>',views.admin_edit_student),
    path('admin_delete_student/<id>',views.admin_delete_student),
    path('admin_view_hall_request',views.admin_view_hall_request),
    path('admin_accept_hall_req/<id>',views.admin_accept_hall_req),
    path('admin_reject_hall_req/<id>',views.admin_reject_hall_req),
   
    path('admin_view_lost',views.admin_view_lost),
    path('admin_give_remarks/<int:request_id>/', views.give_remarks),
    path('admin_manage_lost/<id>/',views.admin_manage_lost),
    path('admin_approve_lost/<id>/',views.admin_approve_lost),
    path('admin_disapprove_lost/<id>',views.admin_disapprove_lost),
    path('admin_verify_found',views.admin_verify_found),
    path('admin_found_more/<id>',views.admin_found_more),
    path('admin_verified_found/<id>',views.admin_verified_found),
    path('admin_reject_found/<id>',views.admin_reject_found),
    


    #------------------TEACHER--------------------
    path('teacher_home',views.teacher_home),
    path('teacher_view_notification',views.teacher_view_notification),
    path('teacher_view_hall',views.teacher_view_hall),
    path('teacher_view_profile',views.teacher_view_profile),
    path('teacher_book_hall_1/<id>',views.teacher_book_hall_1),
    path('teacher_book_hall/<id>',views.teacher_book_hall),
    path('teacher_view_hall_request',views.teacher_view_hall_request),
    path('teacher_edit_profile',views.teacher_edit_profile),
    path('hall_conflict_suggestions',views.teacher_book_hall_1),
    path('teacher_book_hall_1/<int:id>', views.teacher_book_hall_1, name='teacher_book_hall_1'),


  

    #------------------ANDROID USER--------------------
    path('and_login',views.and_login),
    path('view_profile',views.view_profile),
    path('edit_profile',views.edit_profile),
    path('update_profile',views.update_profile),
    path('android_view_notification',views.android_view_notification),
    
    path('and_add_lost',views.and_add_lost),
    path('and_view_lost',views.and_view_lost),
    path('and_found_lost',views.and_found_lost),

    path('chatbot/', views.chatbot_handler),
    #------------------student--------------------
    path('student_home',views.student_home),
    path('student_view_notification',views.student_view_notification),
    path('student_view_profile',views.student_view_profile),
    path('student_edit_profile',views.student_edit_profile),
    path('student_lost',views.student_lost),
    path('student_my_lost/',views.student_my_lost),
    path('student_lost_details/<id>',views.student_lost_details),
    path('student_report_found/<id>',views.student_report_found),
]
