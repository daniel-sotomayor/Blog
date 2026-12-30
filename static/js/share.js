function copyShareUrl(url, button) {
    if (!navigator.clipboard) {
        return;
    }
    navigator.clipboard.writeText(url).then(() => {
        const label = button.querySelector("[data-copy-label]");
        if (label) {
            const original = label.textContent;
            label.textContent = "¡Copiado!";
            setTimeout(() => {
                label.textContent = original;
            }, 2000);
        }
    });
}

function setCookieConsent(value) {
    try {
        localStorage.setItem("cookie_consent", value);
    } catch {}
    document.cookie = `cookie_consent=${value}; path=/; max-age=31536000; SameSite=Lax`;
    const banner = document.getElementById("cookie-banner");
    if (banner) banner.classList.add("hidden");
}

document.addEventListener("DOMContentLoaded", () => {
    const banner = document.getElementById("cookie-banner");
    if (banner) {
        const hasConsent = document.cookie.includes("cookie_consent=") || (() => {
            try { return Boolean(localStorage.getItem("cookie_consent")); } catch { return false; }
        })();
        if (!hasConsent) banner.classList.remove("hidden");
    }

    const menuBtn = document.getElementById("mobile-menu-btn");
    const mobileMenu = document.getElementById("mobile-menu");
    if (menuBtn && mobileMenu) {
        menuBtn.addEventListener("click", () => {
            mobileMenu.classList.toggle("hidden");
        });
    }

    // Aparición suave al hacer scroll (2D)
    const revealEls = document.querySelectorAll(".reveal-on-scroll");
    if ("IntersectionObserver" in window && revealEls.length) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });
        revealEls.forEach((el) => observer.observe(el));
    } else {
        revealEls.forEach((el) => el.classList.add("is-visible"));
    }

    // Efecto 3D sutil al mover el cursor sobre tarjetas (solo en escritorio / puntero fino)
    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const finePointer = window.matchMedia("(pointer: fine)").matches;
    if (!prefersReduced && finePointer) {
        document.querySelectorAll(".card-3d").forEach((card) => {
            card.addEventListener("mousemove", (e) => {
                const rect = card.getBoundingClientRect();
                const x = (e.clientX - rect.left) / rect.width - 0.5;
                const y = (e.clientY - rect.top) / rect.height - 0.5;
                const rotateX = (-y * 5).toFixed(2);
                const rotateY = (x * 5).toFixed(2);
                card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-4px)`;
            });
            card.addEventListener("mouseleave", () => {
                card.style.transform = "";
            });
        });
    }

    document.querySelectorAll("[data-newsletter-form]").forEach((form) => {
        form.addEventListener("submit", async (e) => {
            e.preventDefault();
            const feedback = form.querySelector("[data-newsletter-feedback]");
            const submitBtn = form.querySelector("button[type='submit']");
            const formData = new FormData(form);
            if (submitBtn) submitBtn.disabled = true;

            try {
                const res = await fetch(form.action, {
                    method: "POST",
                    headers: { "X-Requested-With": "XMLHttpRequest" },
                    body: formData,
                });
                const data = await res.json();
                if (feedback) {
                    feedback.textContent = data.message;
                    feedback.className = data.ok
                        ? "mt-2 text-sm text-emerald-700 font-medium"
                        : "mt-2 text-sm text-rose-600 font-medium";
                    feedback.classList.remove("hidden");
                }
                if (data.ok) form.reset();
            } catch {
                form.submit();
            } finally {
                if (submitBtn) submitBtn.disabled = false;
            }
        });
    });
});
