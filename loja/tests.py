from decimal import Decimal

from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Produto


class LojaTests(TestCase):
    def setUp(self):
        self.produto = Produto.objects.create(
            nome="Controle Sem Fio Gamer Pro",
            vendedor="TechGames",
            slug="controle-sem-fio-gamer-pro",
            descricao="Controle ergonômico com bateria recarregável.",
            preco=Decimal("189.90"),
            estilo_card=Produto.EstiloCard.AZUL,
        )
        self.outro_produto = Produto.objects.create(
            nome="Fone de Ouvido Bluetooth ANC",
            vendedor="SomMax",
            slug="fone-de-ouvido-bluetooth-anc",
            descricao="Cancelamento de ruído ativo e estojo compacto.",
            preco=Decimal("249.90"),
            estilo_card=Produto.EstiloCard.ROXO,
        )

    def test_get_absolute_url(self):
        self.assertEqual(
            self.produto.get_absolute_url(),
            "/comprar/controle-sem-fio-gamer-pro/",
        )

    def test_lista_produtos_status_200(self):
        response = self.client.get(reverse("loja:lista"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Controle Sem Fio Gamer Pro")
        self.assertContains(response, "Fone de Ouvido Bluetooth ANC")
        self.assertContains(response, 'href="/criar/"')
        self.assertContains(response, "Pôr no carrinho")
        self.assertNotContains(response, "Política de trocas")
        self.assertNotContains(response, "didátic")

    def test_busca_produtos_por_nome_ou_vendedor(self):
        response = self.client.get(reverse("loja:lista"), {"q": "TechGames"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Controle Sem Fio Gamer Pro")
        self.assertNotContains(response, "Fone de Ouvido Bluetooth ANC")

    def test_comprar_produto_status_200(self):
        response = self.client.get(self.produto.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Controle Sem Fio Gamer Pro")
        self.assertContains(response, "189,90")
        self.assertContains(response, "Pôr no carrinho")
        self.assertNotContains(response, "Política de trocas")
        self.assertNotContains(response, "didátic")

    def test_criar_produto_get_e_post_slug_unico(self):
        response_get = self.client.get(reverse("loja:criar"))
        self.assertEqual(response_get.status_code, 200)
        self.assertContains(response_get, "Criar novo produto")

        dados = {
            "nome": "Caneca Teste",
            "vendedor": "Minha Loja",
            "preco": "45.00",
            "descricao": "Caneca muito resistente.",
            "estilo_card": Produto.EstiloCard.VERDE,
        }
        r1 = self.client.post(reverse("loja:criar"), dados)
        self.assertRedirects(r1, "/comprar/caneca-teste/")

        r2 = self.client.post(reverse("loja:criar"), dados)
        self.assertRedirects(r2, "/comprar/caneca-teste-2/")

    def test_admin_login_status_200(self):
        response = self.client.get(reverse("admin:login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Login")

    @override_settings(DEBUG=False)
    def test_pagina_404_personalizada(self):
        response = self.client.get("/pagina-que-nao-existe/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Não encontramos essa página", status_code=404)
