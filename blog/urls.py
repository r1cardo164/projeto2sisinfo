# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostListView.as_view(), name='post-list'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('post/novo/', views.PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/editar/', views.PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/apagar/', views.PostDeleteView.as_view(), name='post-delete'),
    path('post/<int:pk>/comentar/', views.adicionar_comentario, name='add-comment'),
    path('categorias/', views.CategoriasListView.as_view(), name='category-list'),
    path('categoria/<int:pk>/', views.CategoriasDetailView.as_view(), name='category-detail'),
]