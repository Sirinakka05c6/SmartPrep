from django.contrib import admin
from django.urls import path,include
from userapp import views as user_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',user_views.index,name='index'),
    path('user/',include('userapp.urls')),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)