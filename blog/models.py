from django.db import models
from django.utils import timezone 

class Post(models.Model):
    # Requisito: ter um campo 'titulo'
    # CharField é para textos curtos.
    titulo = models.CharField(max_length=200)

    # Requisito: ter um campo 'conteudo' (que aceitará HTML)
    # TextField é usado para textos longos.
    conteudo = models.TextField()

    # Requisito: ter um campo de data 'DateTimeField'
    # 'default=timezone.now' preenche a data e hora automaticamente
    # quando o post for criado.
    data_postagem = models.DateTimeField(default=timezone.now)

    def __str__(self):
        # Isso é opcional, mas ajuda a ver o nome do post
        # no painel de admin, em vez de "Post object (1)"
        return self.titulo