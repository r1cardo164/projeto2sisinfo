# blog/models.py

from django.db import models
from django.utils import timezone
from django.conf import settings

class Categorias(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_postagem = models.DateTimeField(default=timezone.now)
    imagem = models.URLField(max_length=500, null=True, blank=True)
    categorias = models.ManyToManyField(Categorias, related_name='posts')

    def __str__(self):
        return self.titulo

class Comentarios(models.Model):
    post = models.ForeignKey('Post', on_delete=models.CASCADE, related_name='comentarios')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField(verbose_name="Comentário")
    data_postagem = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-data_postagem']

    def __str__(self):
        return f'Comentário de {self.author} em {self.post}'