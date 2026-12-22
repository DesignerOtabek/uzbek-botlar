/* Uzbek Botlar — Frontend Interactions */
(function () {
  const htmlEl = document.documentElement;
  const savedTheme = localStorage.getItem("ub_theme");
  if (savedTheme === "light" || savedTheme === "dark") {
    htmlEl.setAttribute("data-theme", savedTheme);
  }

  const themeBtn = document.getElementById("themeToggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = htmlEl.getAttribute("data-theme") === "light" ? "dark" : "light";
      htmlEl.setAttribute("data-theme", next);
      localStorage.setItem("ub_theme", next);
    });
  }

  document.addEventListener("keydown", (e) => {
    const searchEl = document.getElementById("botSearchInput");
    if (!searchEl) return;
    if (
      e.key === "/" &&
      !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)
    ) {
      e.preventDefault();
      searchEl.focus();
    }
  });

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // Catalog Search & Category Filter
  const searchInput = document.getElementById("botSearchInput");
  const filterBtns = document.querySelectorAll("[data-category-filter]");
  const botsGrid = document.getElementById("botsGrid");
  const emptyMsg = document.getElementById("emptyCatalogMsg");
  let activeCategory = "all";

  function applyCatalogFilter() {
    if (!botsGrid) return;
    const q = (searchInput ? searchInput.value : "").trim().toLowerCase();
    const cards = botsGrid.querySelectorAll(".bot-card");
    let visibleCount = 0;

    cards.forEach((card) => {
      const cat = card.getAttribute("data-category") || "";
      const hay = (card.getAttribute("data-search") || "").toLowerCase();
      const catMatch = activeCategory === "all" || cat === activeCategory;
      const textMatch = !q || hay.includes(q);
      const show = catMatch && textMatch;
      card.style.display = show ? "flex" : "none";
      if (show) visibleCount++;
    });

    if (emptyMsg) {
      emptyMsg.style.display = visibleCount === 0 ? "block" : "none";
    }
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      activeCategory = btn.getAttribute("data-category-filter") || "all";
      applyCatalogFilter();
    });
  });

  if (searchInput) {
    searchInput.addEventListener("input", applyCatalogFilter);
  }

  // Quick View PRO Modal
  const modal = document.getElementById("quickViewModal");
  const modalBody = document.getElementById("quickViewBody");
  const closeModalBtn = document.getElementById("closeQuickView");

  function closeQuickModal() {
    if (modal) modal.classList.remove("open");
  }

  if (closeModalBtn) closeModalBtn.addEventListener("click", closeQuickModal);
  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeQuickModal();
    });
  }

  document.addEventListener("click", async (e) => {
    const trigger = e.target.closest("[data-quick-view]");
    if (!trigger || !modal || !modalBody) return;
    const slug = trigger.getAttribute("data-quick-view");
    const lang = htmlEl.getAttribute("data-lang") || "uz";

    modal.classList.add("open");
    modalBody.innerHTML = `<div style="padding:2rem;text-align:center;color:var(--text-secondary)">Loading...</div>`;

    try {
      const res = await fetch(`/api/bots/${encodeURIComponent(slug)}?lang=${encodeURIComponent(lang)}`);
      if (!res.ok) throw new Error("Not found");
      const bot = await res.json();

      const featuresHtml = (bot.features_localized || [])
        .map(
          (f) => `
          <div class="feature-item">
            <div class="feature-item-icon">${escapeHtml(f.icon || "✨")}</div>
            <div>
              <strong>${escapeHtml(f.title)}</strong>
              <div style="font-size:0.86rem;color:var(--text-secondary);margin-top:0.2rem">${escapeHtml(f.desc)}</div>
            </div>
          </div>`
        )
        .join("");

      const techHtml = (bot.tech_stack || [])
        .map((t) => `<span class="tech-tag">${escapeHtml(t)}</span>`)
        .join("");

      const arch = bot.architecture_localized || {};
      modalBody.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:1rem;margin-bottom:1.25rem">
          <div style="display:flex;gap:0.9rem;align-items:center">
            <div class="bot-icon">${escapeHtml(bot.icon_emoji || "🤖")}</div>
            <div>
              <h2 style="margin:0;font-size:1.45rem">${escapeHtml(bot.name)}</h2>
              <div class="bot-handle">${escapeHtml(bot.telegram_username)} • ${escapeHtml(bot.price_label)}</div>
            </div>
          </div>
          <span class="badge badge-live">${escapeHtml(bot.badge_text || "PRO")}</span>
        </div>

        <p style="color:var(--text-secondary);margin-bottom:1.25rem">${escapeHtml(bot.description || bot.tagline)}</p>

        <div style="display:grid;gap:0.75rem;margin-bottom:1.25rem">${featuresHtml}</div>

        <div style="padding:1rem;border-radius:14px;background:var(--bg-elevated);border:1px solid var(--border-subtle);margin-bottom:1.25rem">
          <div style="font-size:0.78rem;font-weight:700;text-transform:uppercase;color:var(--accent-blue);margin-bottom:0.45rem">Architecture & Security</div>
          <div style="font-size:0.86rem;color:var(--text-secondary)">
            <div>Uptime: <strong class="mono">${escapeHtml(arch.uptime || "99.9%")}</strong> • Latency: <strong class="mono">${escapeHtml(arch.response_time || "<120ms")}</strong></div>
            <div style="margin-top:0.35rem">${escapeHtml(arch.security_notes || "")}</div>
          </div>
        </div>

        <div class="tech-tags" style="margin-bottom:1.4rem">${techHtml}</div>

        <div style="display:flex;flex-wrap:wrap;gap:0.75rem">
          <a class="btn btn-primary" href="${escapeHtml(bot.telegram_url)}" target="_blank" rel="noopener">Telegram (${escapeHtml(bot.telegram_username)}) ↗</a>
          <a class="btn btn-secondary" href="/bots/${encodeURIComponent(bot.slug)}?lang=${encodeURIComponent(lang)}">Full PRO Page →</a>
        </div>
      `;
    } catch {
      modalBody.innerHTML = `<div style="padding:2rem;text-align:center;color:var(--accent-rose)">Ma'lumot yuklanmadi.</div>`;
    }
  });

  // Interactive Custom Bot Calculator
  const calcContainer = document.getElementById("botCalculator");
  if (calcContainer) {
    let selectedType = { name: "Marketplace / Do'kon", price: 250, days: 7 };
    const selectedModules = new Map();
    let isExpress = false;

    const estBudgetEl = document.getElementById("calcEstBudget");
    const estDaysEl = document.getElementById("calcEstDays");
    const applyBtn = document.getElementById("calcApplyBtn");

    function updateCalculator() {
      let totalUsd = selectedType.price;
      let totalDays = selectedType.days;

      selectedModules.forEach((mod) => {
        totalUsd += mod.price;
        totalDays += mod.days;
      });

      if (isExpress) {
        totalUsd = Math.round(totalUsd * 1.3);
        totalDays = Math.max(2, Math.ceil(totalDays * 0.55));
      }

      const maxUsd = Math.round(totalUsd * 1.25);
      if (estBudgetEl) estBudgetEl.textContent = `$${totalUsd} – $${maxUsd}`;
      if (estDaysEl) estDaysEl.textContent = `${totalDays}`;
    }

    calcContainer.querySelectorAll("[data-calc-type]").forEach((el) => {
      el.addEventListener("click", () => {
        calcContainer.querySelectorAll("[data-calc-type]").forEach((x) => x.classList.remove("selected"));
        el.classList.add("selected");
        selectedType = {
          name: el.getAttribute("data-label") || "Custom Bot",
          price: Number(el.getAttribute("data-price") || 200),
          days: Number(el.getAttribute("data-days") || 5),
        };
        updateCalculator();
      });
    });

    calcContainer.querySelectorAll("[data-calc-mod]").forEach((el) => {
      el.addEventListener("click", () => {
        const key = el.getAttribute("data-calc-mod");
        if (selectedModules.has(key)) {
          selectedModules.delete(key);
          el.classList.remove("selected");
        } else {
          selectedModules.set(key, {
            label: el.getAttribute("data-label") || key,
            price: Number(el.getAttribute("data-price") || 50),
            days: Number(el.getAttribute("data-days") || 1),
          });
          el.classList.add("selected");
        }
        updateCalculator();
      });
    });

    calcContainer.querySelectorAll("[data-calc-speed]").forEach((el) => {
      el.addEventListener("click", () => {
        calcContainer.querySelectorAll("[data-calc-speed]").forEach((x) => x.classList.remove("selected"));
        el.classList.add("selected");
        isExpress = el.getAttribute("data-calc-speed") === "express";
        updateCalculator();
      });
    });

    if (applyBtn) {
      applyBtn.addEventListener("click", () => {
        const typeInput = document.getElementById("orderBotType");
        const budgetInput = document.getElementById("orderBudget");
        const descInput = document.getElementById("orderDescription");
        const timelineInput = document.getElementById("orderTimeline");
        const modLabels = Array.from(selectedModules.values()).map((m) => m.label);

        if (typeInput) typeInput.value = selectedType.name;
        if (budgetInput && estBudgetEl) budgetInput.value = estBudgetEl.textContent;
        if (timelineInput) timelineInput.value = isExpress ? "express" : "standard";
        if (descInput) {
          const modsText = modLabels.length ? modLabels.join(", ") : "Standart to'plam";
          descInput.value = `Yo'nalish: ${selectedType.name}\nModullar: ${modsText}\n`;
        }
        document.getElementById("orderSection")?.scrollIntoView({ behavior: "smooth" });
      });
    }

    updateCalculator();
  }

  // Order Form Submission
  const orderForm = document.getElementById("customOrderForm");
  if (orderForm) {
    orderForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const submitBtn = document.getElementById("orderSubmitBtn");
      const resultBox = document.getElementById("orderResultBox");
      const lang = htmlEl.getAttribute("data-lang") || "uz";

      const selectedMods = [];
      document.querySelectorAll("[data-calc-mod].selected").forEach((el) => {
        selectedMods.push(el.getAttribute("data-label") || el.getAttribute("data-calc-mod"));
      });

      const payload = {
        client_name: document.getElementById("orderName").value,
        client_telegram: document.getElementById("orderTelegram").value,
        client_phone: document.getElementById("orderPhone").value,
        bot_type: document.getElementById("orderBotType").value,
        budget_estimate: document.getElementById("orderBudget").value,
        timeline: document.getElementById("orderTimeline").value,
        description: document.getElementById("orderDescription").value,
        selected_modules: selectedMods,
        language: lang,
      };

      if (submitBtn) submitBtn.disabled = true;
      try {
        const res = await fetch("/api/orders", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        const data = await res.json();
        if (!res.ok) throw new Error(data.detail || "Xatolik");

        if (resultBox) {
          resultBox.style.display = "block";
          document.getElementById("orderTrackCode").textContent = data.order.tracking_code;
          const tgLinkEl = document.getElementById("orderTgLink");
          if (tgLinkEl) tgLinkEl.href = data.telegram_link;
        }
        orderForm.reset();
      } catch (err) {
        alert("Buyurtma yuborishda xatolik: " + err.message);
      } finally {
        if (submitBtn) submitBtn.disabled = false;
      }
    });
  }
})();
