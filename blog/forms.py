from django import forms
from .models import Post, Comentarios, Categorias

class PostForm(forms.ModelForm):
    class Meta:
        model = Post  
        fields = ['titulo', 'conteudo', 'imagem']

class ComentariosForm(forms.ModelForm):
    class Meta:
        model = Comentarios
        fields = ['text']
        labels = {
            'text': 'Deixe seu comentário',
        }