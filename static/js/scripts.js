

        /* ========================================================
           VARIABLES
        ========================================================= */

        const header =
            document.getElementById("header");

        const mobileMenu =
            document.getElementById("mobileMenu");

        const mainNav =
            document.getElementById("mainNav");

        const cartCount =
            document.getElementById("cartCount");

        const cartContent =
            document.getElementById("cartContent");

        let cart = [];


        /* ========================================================
           HEADER AL HACER SCROLL
        ========================================================= */

        window.addEventListener("scroll", () => {

            if (window.scrollY > 20) {

                header.classList.add("scrolled");

            } else {

                header.classList.remove("scrolled");

            }

        });


        /* ========================================================
           MENU MOVIL
        ========================================================= */

        mobileMenu.addEventListener("click", () => {

            const active =
                mainNav.classList.toggle("active");

            mobileMenu.setAttribute(
                "aria-expanded",
                active
            );

            mobileMenu.textContent =
                active ? "✕" : "☰";

        });


        document.querySelectorAll(".nav-link").forEach(link => {

            link.addEventListener("click", () => {

                mainNav.classList.remove("active");

                mobileMenu.setAttribute(
                    "aria-expanded",
                    "false"
                );

                mobileMenu.textContent = "☰";

            });

        });


        /* ========================================================
           MODALES
        ========================================================= */

        function openModal(id) {

            const modal =
                document.getElementById(id);

            modal.classList.add("active");

            document.body.style.overflow =
                "hidden";

        }


        function closeModal(id) {

            const modal =
                document.getElementById(id);

            modal.classList.remove("active");

            document.body.style.overflow = "";

        }


        document
            .getElementById("loginButton")
            .addEventListener("click", () => {

                openModal("loginModal");

            });


        document
            .getElementById("registerButton")
            .addEventListener("click", () => {

                openModal("registerModal");

            });


        document
            .getElementById("cartButton")
            .addEventListener("click", () => {

                updateCartModal();

                openModal("cartModal");

            });


        document
            .querySelectorAll("[data-close]")
            .forEach(button => {

                button.addEventListener("click", () => {

                    closeModal(
                        button.dataset.close
                    );

                });

            });


        document
            .querySelectorAll(".modal")
            .forEach(modal => {

                modal.addEventListener("click", event => {

                    if (
                        event.target === modal
                    ) {

                        closeModal(
                            modal.id
                        );

                    }

                });

            });


        document.addEventListener(
            "keydown",
            event => {

                if (
                    event.key === "Escape"
                ) {

                    document
                        .querySelectorAll(".modal.active")
                        .forEach(modal => {

                            closeModal(
                                modal.id
                            );

                        });

                }

            }
        );


        /* ========================================================
           CARRITO
        ========================================================= */

        document
            .querySelectorAll(".add-cart")
            .forEach(button => {

                button.addEventListener(
                    "click",
                    () => {

                        const product =
                            button.dataset.product;

                        cart.push(product);

                        cartCount.textContent =
                            cart.length;

                        button.textContent =
                            "✓ Agregado";

                        button.style.background =
                            "#16b879";

                        setTimeout(() => {

                            button.textContent =
                                "Añadir al carrito";

                            button.style.background =
                                "";

                        }, 1200);

                    }
                );

            });


        function updateCartModal() {

            if (cart.length === 0) {

                cartContent.innerHTML = `
                    <span class="cart-empty-icon">🛒</span>
                    Tu carrito está vacío.
                `;

                return;
            }


            let html = "";

            cart.forEach((product, index) => {

                html += `
                    <div
                        style="
                            display:flex;
                            justify-content:space-between;
                            padding:12px 0;
                            border-bottom:1px solid #eee;
                            font-size:13px;
                        "
                    >

                        <span>
                            ${index + 1}. ${product}
                        </span>

                        <strong>
                            ✓
                        </strong>

                    </div>
                `;

            });


            cartContent.innerHTML =
                html +
                `
                    <button
                        class="btn btn-primary"
                        style="width:100%;margin-top:20px;"
                        onclick="alert('Compra simulada correctamente.')"
                    >
                        Continuar compra →
                    </button>
                `;

        }


        /* ========================================================
           BUSCADOR
        ========================================================= */

        const searchInput =
            document.getElementById("searchInput");

        const searchButton =
            document.getElementById("searchButton");


        function searchProducts() {

            const value =
                searchInput.value
                    .trim()
                    .toLowerCase();

            const products =
                document.querySelectorAll(
                    ".product-card"
                );


            products.forEach(product => {

                const name =
                    product.dataset.name
                        .toLowerCase();

                if (
                    value === "" ||
                    name.includes(value)
                ) {

                    product.style.display =
                        "";

                } else {

                    product.style.display =
                        "none";

                }

            });

            document
                .getElementById("productos")
                .scrollIntoView({
                    behavior: "smooth"
                });

        }


        searchButton.addEventListener(
            "click",
            searchProducts
        );


        searchInput.addEventListener(
            "keydown",
            event => {

                if (
                    event.key === "Enter"
                ) {

                    searchProducts();

                }

            }
        );


        /* ========================================================
           FORMULARIO LOGIN
        ========================================================= */

        document
            .getElementById("loginForm")
            .addEventListener("submit", event => {

                event.preventDefault();

                const message =
                    document.getElementById(
                        "loginMessage"
                    );

                message.textContent =
                    "Inicio de sesión simulado correctamente.";

                message.classList.add("show");

            });


        /* ========================================================
           FORMULARIO REGISTRO
        ========================================================= */

        document
            .getElementById("registerForm")
            .addEventListener("submit", event => {

                event.preventDefault();

                const message =
                    document.getElementById(
                        "registerMessage"
                    );

                message.textContent =
                    "¡Cuenta creada correctamente!";

                message.classList.add("show");

            });


        /* ========================================================
           CARRUSEL DE GORRAS
        ========================================================= */

        const hatTrack = document.getElementById("hatTrack");
        const carouselPrev = document.getElementById("carouselPrev");
        const carouselNext = document.getElementById("carouselNext");
        const carouselDots = document.getElementById("carouselDots");

        if (hatTrack && carouselPrev && carouselNext && carouselDots) {

            const slides = Array.from(hatTrack.querySelectorAll(".hat-slide"));
            const visibleCards = () => window.innerWidth <= 560 ? 1 : (window.innerWidth <= 800 ? 2 : 3);
            let currentIndex = 0;

            function buildDots() {
                carouselDots.innerHTML = "";
                const pages = Math.max(1, Math.ceil(slides.length / visibleCards()));

                for (let i = 0; i < pages; i++) {
                    const dot = document.createElement("button");
                    dot.className = "carousel-dot" + (i === 0 ? " active" : "");
                    dot.setAttribute("aria-label", `Ir al grupo ${i + 1}`);
                    dot.addEventListener("click", () => goToPage(i));
                    carouselDots.appendChild(dot);
                }
            }

            function goToPage(page) {
                const cards = visibleCards();
                currentIndex = Math.min(page * cards, Math.max(0, slides.length - cards));
                const target = slides[currentIndex];
                if (target) {
                    hatTrack.scrollTo({ left: target.offsetLeft, behavior: "smooth" });
                }
                updateDots();
            }

            function updateDots() {
                const dots = Array.from(carouselDots.children);
                const page = Math.round(currentIndex / visibleCards());
                dots.forEach((dot, index) => dot.classList.toggle("active", index === page));
            }

            function step(direction) {
                const next = currentIndex + (direction * visibleCards());
                const maxIndex = Math.max(0, slides.length - visibleCards());
                currentIndex = Math.max(0, Math.min(next, maxIndex));
                const target = slides[currentIndex];
                if (target) {
                    hatTrack.scrollTo({ left: target.offsetLeft, behavior: "smooth" });
                }
                updateDots();
            }

            carouselPrev.addEventListener("click", () => step(-1));
            carouselNext.addEventListener("click", () => step(1));

            hatTrack.addEventListener("scroll", () => {
                let nearest = 0;
                let distance = Infinity;
                slides.forEach((slide, index) => {
                    const d = Math.abs(hatTrack.scrollLeft - slide.offsetLeft);
                    if (d < distance) { distance = d; nearest = index; }
                });
                currentIndex = nearest;
                updateDots();
            });

            window.addEventListener("resize", buildDots);
            buildDots();
        }

        /* ========================================================
           NEWSLETTER
        ========================================================= */

        document
            .getElementById("newsletterForm")
            .addEventListener(
                "submit",
                event => {

                    event.preventDefault();

                    const email =
                        document
                            .getElementById(
                                "newsletterEmail"
                            )
                            .value;

                    alert(
                        "¡Gracias por suscribirte, " +
                        email +
                        "!"
                    );

                    event.target.reset();

                }
            );


        /* ========================================================
           BOTON VER TODOS
        ========================================================= */

        document
            .getElementById("showAllProducts")
            .addEventListener(
                "click",
                () => {

                    document
                        .querySelectorAll(
                            ".product-card"
                        )
                        .forEach(product => {

                            product.style.display =
                                "";

                        });

                    searchInput.value = "";

                }
            );
