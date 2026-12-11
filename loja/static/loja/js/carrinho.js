(function () {
    const STORAGE_KEY = "mercado_preso_carrinho";

    function carregarCarrinho() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY);
            const parsed = raw ? JSON.parse(raw) : [];
            return Array.isArray(parsed) ? parsed : [];
        } catch (e) {
            return [];
        }
    }

    function salvarCarrinho(itens) {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(itens));
    }

    function formatarMoeda(valor) {
        return Number(valor || 0).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
        });
    }

    function parsePreco(valor) {
        if (typeof valor === "number") return valor;
        const limpo = String(valor || "0").replace(",", ".");
        const num = parseFloat(limpo);
        return Number.isNaN(num) ? 0 : num;
    }

    function atualizarInterface() {
        const itens = carregarCarrinho();
        const badge = document.getElementById("carrinhoBadge");
        const listaEl = document.getElementById("carrinhoItens");
        const vazioEl = document.getElementById("carrinhoVazio");
        const resumoEl = document.getElementById("carrinhoResumo");
        const totalEl = document.getElementById("carrinhoTotal");

        const totalQtd = itens.reduce((acc, item) => acc + item.qtd, 0);
        if (badge) {
            badge.textContent = String(totalQtd);
            badge.classList.toggle("d-none", totalQtd === 0);
        }

        if (!listaEl || !vazioEl || !resumoEl || !totalEl) return;

        listaEl.innerHTML = "";
        if (itens.length === 0) {
            vazioEl.classList.remove("d-none");
            resumoEl.classList.add("d-none");
            totalEl.textContent = formatarMoeda(0);
            return;
        }

        vazioEl.classList.add("d-none");
        resumoEl.classList.remove("d-none");

        let total = 0;
        itens.forEach((item) => {
            total += item.preco * item.qtd;

            const card = document.createElement("div");
            card.className = "d-flex align-items-center gap-3 border rounded-3 p-2 bg-white";

            const thumb = item.imagem
                ? `<img src="${item.imagem}" alt="${item.nome}" class="cart-item-img flex-shrink-0">`
                : `<div class="cart-item-img d-flex align-items-center justify-content-center text-secondary flex-shrink-0"><i class="bi bi-bag-fill fs-5"></i></div>`;

            card.innerHTML = `
                ${thumb}
                <div class="flex-grow-1 min-w-0">
                    <a href="${item.url}" class="fw-semibold text-dark text-decoration-none d-block text-truncate">${item.nome}</a>
                    <div class="small text-secondary">${formatarMoeda(item.preco)} cada</div>
                    <div class="d-flex align-items-center gap-2 mt-2">
                        <button type="button" class="btn btn-outline-secondary btn-sm py-0 px-2" data-cart-dec="${item.id}" aria-label="Diminuir quantidade">-</button>
                        <span class="small fw-semibold">${item.qtd}</span>
                        <button type="button" class="btn btn-outline-secondary btn-sm py-0 px-2" data-cart-inc="${item.id}" aria-label="Aumentar quantidade">+</button>
                        <button type="button" class="btn btn-link btn-sm text-danger text-decoration-none ms-auto p-0" data-cart-rem="${item.id}">Remover</button>
                    </div>
                </div>
            `;
            listaEl.appendChild(card);
        });

        totalEl.textContent = formatarMoeda(total);
    }

    function adicionarAoCarrinho(dados) {
        const itens = carregarCarrinho();
        const existente = itens.find((item) => String(item.id) === String(dados.id));
        if (existente) {
            existente.qtd += 1;
        } else {
            itens.push({
                id: String(dados.id),
                nome: dados.nome,
                preco: parsePreco(dados.preco),
                imagem: dados.imagem || "",
                url: dados.url || "/",
                qtd: 1,
            });
        }
        salvarCarrinho(itens);
        atualizarInterface();
    }

    function alterarQuantidade(id, delta) {
        let itens = carregarCarrinho();
        itens = itens
            .map((item) => (item.id === String(id) ? { ...item, qtd: item.qtd + delta } : item))
            .filter((item) => item.qtd > 0);
        salvarCarrinho(itens);
        atualizarInterface();
    }

    function removerItem(id) {
        const itens = carregarCarrinho().filter((item) => item.id !== String(id));
        salvarCarrinho(itens);
        atualizarInterface();
    }

    document.addEventListener("DOMContentLoaded", () => {
        atualizarInterface();

        const toastEl = document.getElementById("toastCarrinho");
        const toastMsgEl = document.getElementById("toastCarrinhoMsg");
        const drawerEl = document.getElementById("carrinhoDrawer");
        const confirmacaoEl = document.getElementById("carrinhoConfirmacao");

        document.addEventListener("click", (event) => {
            const addBtn = event.target.closest("[data-add-cart]");
            if (addBtn) {
                if (confirmacaoEl) confirmacaoEl.classList.add("d-none");

                const dados = {
                    id: addBtn.dataset.id,
                    nome: addBtn.dataset.nome,
                    preco: addBtn.dataset.preco,
                    imagem: addBtn.dataset.imagem,
                    url: addBtn.dataset.url,
                };
                adicionarAoCarrinho(dados);

                if (addBtn.dataset.openDrawer === "true" && drawerEl && window.bootstrap) {
                    window.bootstrap.Offcanvas.getOrCreateInstance(drawerEl).show();
                } else if (toastEl && window.bootstrap) {
                    if (toastMsgEl) {
                        toastMsgEl.textContent = `"${dados.nome}" adicionado ao carrinho!`;
                    }
                    window.bootstrap.Toast.getOrCreateInstance(toastEl).show();
                }
                return;
            }

            const incBtn = event.target.closest("[data-cart-inc]");
            if (incBtn) {
                alterarQuantidade(incBtn.dataset.cartInc, 1);
                return;
            }

            const decBtn = event.target.closest("[data-cart-dec]");
            if (decBtn) {
                alterarQuantidade(decBtn.dataset.cartDec, -1);
                return;
            }

            const remBtn = event.target.closest("[data-cart-rem]");
            if (remBtn) {
                removerItem(remBtn.dataset.cartRem);
            }
        });

        const limparBtn = document.getElementById("btnLimparCarrinho");
        if (limparBtn) {
            limparBtn.addEventListener("click", () => {
                salvarCarrinho([]);
                if (confirmacaoEl) confirmacaoEl.classList.add("d-none");
                atualizarInterface();
            });
        }

        const finalizarBtn = document.getElementById("btnFinalizarCarrinho");
        if (finalizarBtn) {
            finalizarBtn.addEventListener("click", () => {
                salvarCarrinho([]);
                atualizarInterface();
                if (confirmacaoEl) confirmacaoEl.classList.remove("d-none");
            });
        }
    });
})();
