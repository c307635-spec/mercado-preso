from django.contrib import admin

from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "vendedor", "preco", "estilo_card")
    list_filter = ("estilo_card",)
    search_fields = ("nome", "vendedor")
    prepopulated_fields = {"slug": ("nome",)}
