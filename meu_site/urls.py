# meu_site/urls.py

from django.contrib import admin
from django.urls import path, include  # 1. Importe o 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),  # 2. Adicione esta linha
]