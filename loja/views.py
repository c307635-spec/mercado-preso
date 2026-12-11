from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Produto


def lista_produtos(request):
    """Exibe a vitrine principal de produtos, com filtro opcional por busca."""
    query = request.GET.get("q", "").strip()
    produtos = Produto.objects.all()
    if query:
        produtos = produtos.filter(
            Q(nome__icontains=query) | Q(vendedor__icontains=query)
        )
    return render(
        request,
        "loja/lista_produtos.html",
        {"produtos": produtos, "query": query},
    )


def comprar_produto(request, slug):
    """Exibe a página de detalhes e compra de um produto."""
    produto = get_object_or_404(Produto, slug=slug)
    return render(request, "loja/comprar_produto.html", {"produto": produto})
