document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // ANO AUTOMÁTICO DO RODAPÉ
    // ==========================================

    const currentYear = document.getElementById("currentYear");

    if (currentYear) {
        currentYear.textContent = new Date().getFullYear();
    }


    // ==========================================
    // NAVBAR AO ROLAR A PÁGINA
    // ==========================================

    const navbar = document.getElementById("mainNavbar");

    function verificarScroll() {

        if (!navbar) {
            return;
        }

        if (window.scrollY > 20) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    }

    window.addEventListener("scroll", verificarScroll);

    verificarScroll();


    // ==========================================
    // ANIMAÇÕES DE ENTRADA
    // ==========================================

    const elementos = document.querySelectorAll(".reveal");

    function mostrarElementos() {

        elementos.forEach(function (elemento) {

            const posicao = elemento.getBoundingClientRect();

            if (posicao.top < window.innerHeight - 80) {
                elemento.classList.add("visible");
            }

        });

    }

    window.addEventListener("scroll", mostrarElementos);

    // Executa uma vez quando a página abre
    mostrarElementos();


    // ==========================================
    // BOTÃO VOLTAR AO TOPO
    // ==========================================

    const botaoTopo = document.getElementById("backToTop");

    if (botaoTopo) {

        window.addEventListener("scroll", function () {

            if (window.scrollY > 400) {
                botaoTopo.classList.add("show");
            } else {
                botaoTopo.classList.remove("show");
            }

        });


        botaoTopo.addEventListener("click", function () {

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        });

    }


    // ==========================================
    // MENU MOBILE DO BOOTSTRAP
    // ==========================================

    const linksMenu = document.querySelectorAll(".navbar-nav .nav-link");

    linksMenu.forEach(function (link) {

        link.addEventListener("click", function () {

            const menu = document.getElementById("navbarMenu");

            if (
                menu &&
                menu.classList.contains("show") &&
                typeof bootstrap !== "undefined"
            ) {

                const menuBootstrap =
                    bootstrap.Collapse.getInstance(menu);

                if (menuBootstrap) {
                    menuBootstrap.hide();
                }

            }

        });

    });


    // ==========================================
    // MENSAGEM DE TESTE
    // ==========================================

    console.log("JavaScript do portfólio carregado com sucesso!");

});