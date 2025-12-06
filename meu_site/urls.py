# meu_site/urls.py
from django.contrib import admin
from django.urls import path, include
from blog.views import SignUpView  

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/', include('django.contrib.auth.urls')),

    path('register/', SignUpView.as_view(), name='register'),
    

    path('', include('blog.urls')),
]