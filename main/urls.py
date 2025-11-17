from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('about/', views.about, name='about'),
    path('cv/', views.cv, name='cv'),
    path('cv/download/', views.download_cv, name='download_cv'),
    path('contact/', views.contact, name='contact'),
    
    # CV Management URLs
    path('cv/create/', views.cv_create, name='cv_create'),
    path('cv/edit/<int:cv_id>/', views.cv_edit, name='cv_edit'),
    
    # Experience URLs
    path('cv/<int:cv_id>/experience/create/', views.experience_create, name='experience_create'),
    path('experience/edit/<int:experience_id>/', views.experience_edit, name='experience_edit'),
    
    # Education URLs
    path('cv/<int:cv_id>/education/create/', views.education_create, name='education_create'),
    path('education/edit/<int:education_id>/', views.education_edit, name='education_edit'),
    
    # Certification URLs
    path('cv/<int:cv_id>/certification/create/', views.certification_create, name='certification_create'),
    path('certification/edit/<int:certification_id>/', views.certification_edit, name='certification_edit'),
    
    # Language URLs
    path('cv/<int:cv_id>/language/create/', views.language_create, name='language_create'),
    path('language/edit/<int:language_id>/', views.language_edit, name='language_edit'),
]
