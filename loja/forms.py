from django import forms

from .models import Produto


class ProdutoForm(forms.ModelForm):
    """Formulário para cadastrar novos produtos diretamente pelo site."""

    class Meta:
        model = Produto
        fields = (
            "nome",
            "vendedor",
            "preco",
            "descricao",
            "imagem",
            "imagem_url",
            "estilo_card",
        )
        widgets = {
            "nome": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Caneca Meme Exclusiva",
                }
            ),
            "vendedor": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Minha Loja",
                }
            ),
            "preco": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "49.90",
                    "step": "0.01",
                    "min": "0",
                }
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Descreva os detalhes, material e diferenciais do produto...",
                }
            ),
            "imagem": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),
            "imagem_url": forms.URLInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "https://exemplo.com/foto.jpg (opcional)",
                }
            ),
            "estilo_card": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }
