from django.db import models
from django.utils import timezone 

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_postagem = models.DateTimeField(default=timezone.now)
    imagem = models.URLField(max_length=1000, null=True, blank=True)

    def __str__(self):
        return self.titulo