from . import views
from django.urls import path, include
from django.conf import settings
urlpatterns = [
    # path('', views.registeruser, name='registeruser'),
    path('registeruser/', views.registeruser, name='registeruser'),  
    
] # + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # Serve media files in developmentmport views
