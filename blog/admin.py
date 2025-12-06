from django.contrib import admin
from .models import Post, Comentarios
from .models import Category
admin.site.register(Post)
admin.site.register(Comentarios)
admin.site.register(Category)