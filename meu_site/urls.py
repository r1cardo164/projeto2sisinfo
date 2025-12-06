# meu_site/urls.py
from django.contrib import admin
from django.urls import path, include
from blog.views import SignUpView  # Importa a view que você acabou de adicionar

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLs de Autenticação (Login, Logout, Reset de senha)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # URL de Cadastro (Chama a sua view nova)
    path('register/', SignUpView.as_view(), name='register'),
    
    # URLs do Blog
    path('', include('blog.urls')),
]