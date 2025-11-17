# blog/views.py

from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
def post_list(request):
    posts = Post.objects.all().order_by('-data_postagem')
    context = {
        'posts': posts
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    context = {
        'post': post
    }
    return render(request, 'blog/post_detail.html', context)
def post_create(request):
    if request.method == "POST":
        novo_titulo = request.POST['titulo']
        novo_conteudo = request.POST['conteudo']
        
        post = Post.objects.create(
            titulo=novo_titulo,
            conteudo=novo_conteudo
        )
        return redirect('blog:post-detail', pk=post.pk)
    
    return render(request, 'blog/post_form.html')
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)  
    if request.method == "POST":
        post.titulo = request.POST['titulo']
        post.conteudo = request.POST['conteudo']
        post.save()
        return redirect('blog:post-detail', pk=post.pk)
    
    context = {
        'post': post
    }
    return render(request, 'blog/post_form.html', context)
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == "POST":
        post.delete()
        return redirect('blog:post-list')

    context = {
        'post': post
    }
    return render(request, 'blog/post_confirm_delete.html', context)