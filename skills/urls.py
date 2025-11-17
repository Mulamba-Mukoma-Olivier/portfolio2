from django.urls import path
from . import views

urlpatterns = [
    path('', views.skills, name='skills'),
    path('create/', views.skill_create, name='skill_create'),
    path('edit/<slug:skill_slug>/', views.skill_edit, name='skill_edit'),
    path('<slug:skill_slug>/', views.skill_detail, name='skill_detail'),
]
