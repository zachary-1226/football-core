"""
URL configuration for FootballCore project.
"""
from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
    
    path('', views.home, name = "home"),
    
    path('home', views.home, name = "home"),
    
    path("matches/", include("matches.urls")),
    
    path("league/", include("league.urls")),
    
    path("history/", include("history.urls")),
    
    path('admin/', admin.site.urls),
    
]
