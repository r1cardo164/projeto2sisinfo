from django import forms
from .models import Post, Comentarios, Category

class PostForm(forms.ModelForm):
    class Meta:
        model = Post  
        fields = ['titulo', 'conteudo', 'imagem', 'categories'] 
        widgets = {
            'categories': forms.CheckboxSelectMultiple(),
        }

class ComentariosForm(forms.ModelForm):
    class Meta:
        model = Comentarios
        fields = ['text']
        labels = {
            'text': 'Deixe seu comentário',
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']