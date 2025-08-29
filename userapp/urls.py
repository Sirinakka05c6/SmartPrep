from django.contrib import admin
from django.urls import path,include
from userapp import views as views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('register/',views.user_register,name='user_register'),
    path('login/', views.user_login, name='user_login'),
    path('otp/', views.user_otp, name='user_otp'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path("logout/",views.user_logout,name="user_logout"),
    path("pdf/",views.pdf,name="pdf"),
    path("profile/", views.user_profile,name="user_profile"),
    path('feedback/', views.feedback, name='feedback'),
    path('chatbot/', views.user_chatbot, name='chatbot'),                   
]