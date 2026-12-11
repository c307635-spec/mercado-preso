from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from .forms import ProdutoForm
from .models import Produto


def _gerar_slug_unico(nome):
    """Gera um slug único a partir do nome do produto."""
    base = slugify(nome) or "produto"
    slug = base
    contador = 2
    while Produto.objects.filter(slug=slug).exists():
        slug = f"{base}-{contador}"
        contador += 1
    return slug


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


def criar_produto(request):
    """Permite criar um novo produto diretamente pela vitrine do site."""
    if request.method == "POST":
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            produto = form.save(commit=False)
            produto.slug = _gerar_slug_unico(produto.nome)
            produto.save()
            messages.success(request, f'Produto "{produto.nome}" criado com sucesso!')
            return redirect(produto.get_absolute_url())
    else:
        form = ProdutoForm()
    return render(request, "loja/criar_produto.html", {"form": form})
