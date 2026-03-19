from django.contrib import admin
from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
	list_display = ("titulo", "autor", "editora", "ano", "paginas")
	search_fields = ("titulo", "autor", "isbn")
