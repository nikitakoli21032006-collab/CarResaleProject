"""
URL configuration for car_marketplace project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path, include  
from cars import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('sell/', views.add_car, name='add_car'), 
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('car/<int:car_id>/', views.car_detail, name='car_detail'),
    
    # Ye nayi line add karni hai:
    path('accounts/', include('accounts.urls')), 
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)