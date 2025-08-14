
from django.contrib import admin
from django.urls import path
from pricing import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('estimate/', views.estimate_view, name='estimate'),
    path('api/estimate', views.api_estimate, name='api_estimate'),
]
