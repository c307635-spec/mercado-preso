from django.urls import path

from . import views

app_name = "loja"

urlpatterns = [
    path("", views.lista_produtos, name="lista"),
    path("criar/", views.criar_produto, name="criar"),
    path("comprar/<slug:slug>/", views.comprar_produto, name="comprar"),
]
