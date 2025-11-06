from django.urls import path
from . import views

app_name = 'siteapp'

urlpatterns = [
    path('', views.home, name='home'),
    path('project/<slug:slug>/', views.project_detail, name='project_detail'),
    path('service/<slug:slug>/', views.service_detail, name='service_detail'),  # new
]
