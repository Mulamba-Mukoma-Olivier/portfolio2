from django.urls import path
from . import views

urlpatterns = [
    path('', views.projects, name='projects'),
    path('create/', views.project_create, name='project_create'),
    path('edit/<int:project_id>/', views.project_edit, name='project_edit'),
    path('<int:project_id>/', views.project_detail, name='project_detail'),
]
