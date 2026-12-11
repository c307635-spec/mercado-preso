from django.db import models
from django.urls import reverse


class Produto(models.Model):
    """Representa um produto exibido na vitrine do marketplace."""

    class EstiloCard(models.TextChoices):
        TERRACOTA = "terracota", "Terracota"
        AZUL = "azul", "Azul"
        VERDE = "verde", "Verde"
        ROXO = "roxo", "Roxo"

    nome = models.CharField("nome do produto", max_length=160)
    vendedor = models.CharField("vendedor ou marca", max_length=120)
    slug = models.SlugField(unique=True)
    descricao = models.TextField("descrição")
    preco = models.DecimalField("preço", max_digits=8, decimal_places=2)
    imagem = models.ImageField(
        "enviar imagem ou GIF",
        upload_to="produtos/",
        blank=True,
        null=True,
    )
    imagem_url = models.URLField(
        "URL da imagem do produto",
        max_length=500,
        blank=True,
        help_text=(
            "Informe o endereço direto de uma imagem "
            "para exibir. Deixe em branco para usar o card colorido."
        ),
    )
    estilo_card = models.CharField(
        "cor do card",
        max_length=12,
        choices=EstiloCard.choices,
        default=EstiloCard.AZUL,
    )

    class Meta:
        ordering = ["-id"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.nome

    def get_absolute_url(self):
        return reverse("loja:comprar", args=[self.slug])
