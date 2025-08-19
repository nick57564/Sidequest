from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('easy/', views.level_easy, name='easy'),
    path('hard/', views.level_hard, name='hard'),
    path('very-hard/', views.level_very_hard, name='very_hard'),
]