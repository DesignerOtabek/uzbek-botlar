/* Uzbek Botlar — Admin Panel Controller */
(function () {
  const toastEl = document.getElementById("adminToast");

  function showToast(msg, isError = false) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.style.borderColor = isError ? "rgba(244,63,94,0.65)" : "rgba(16,185,129,0.65)";
    toastEl.classList.add("show");
    setTimeout(() => toastEl.classList.remove("show"), 3200);
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // Tab navigation
  const navBtns = document.querySelectorAll("[data-admin-tab]");
  const tabPanels = document.querySelectorAll("[data-tab-panel]");
  navBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-admin-tab");
      navBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      tabPanels.forEach((p) => {
        p.style.display = p.getAttribute("data-tab-panel") === target ? "block" : "none";
      });
    });
  });

  // Bot Modal & Dynamic Builders
  const botModal = document.getElementById("botEditorModal");
  const botForm = document.getElementById("botEditorForm");
  const featuresList = document.getElementById("featuresBuilder");
  const metricsList = document.getElementById("metricsBuilder");
  const faqList = document.getElementById("faqBuilder");

  let botsCache = window.__INITIAL_BOTS__ || [];

  function addFeatureRow(data = {}) {
    const row = document.createElement("div");
    row.className = "panel-card";
    row.style.padding = "0.9rem";
    row.style.marginBottom = "0.6rem";
    row.innerHTML = `
      <div style="display:grid;grid-template-columns:70px 1fr auto;gap:0.6rem;margin-bottom:0.5rem">
        <input type="text" class="feat-icon" placeholder="⚡" value="${escapeHtml(data.icon || "✨")}">
        <input type="text" class="feat-title" placeholder="Funksiya nomi (masalan: Click & Payme)" value="${escapeHtml(data.title_uz || "")}">
        <button type="button" class="btn btn-sm btn-danger remove-row-btn">✕</button>
      </div>
      <input type="text" class="feat-desc" placeholder="Qisqa tavsif..." value="${escapeHtml(data.desc_uz || "")}">
    `;
    row.querySelector(".remove-row-btn").addEventListener("click", () => row.remove());
    featuresList.appendChild(row);
  }

  function addMetricRow(data = {}) {
    const row = document.createElement("div");
    row.style.display = "grid";
    row.style.gridTemplateColumns = "110px 1fr auto";
    row.style.gap = "0.5rem";
    row.style.marginBottom = "0.5rem";
    row.innerHTML = `
      <input type="text" class="metric-val" placeholder="13+" value="${escapeHtml(data.value || "")}">
      <input type="text" class="metric-label" placeholder="Bo'limlar soni" value="${escapeHtml(data.label_uz || "")}">
      <button type="button" class="btn btn-sm btn-danger remove-row-btn">✕</button>
    `;
    row.querySelector(".remove-row-btn").addEventListener("click", () => row.remove());
    metricsList.appendChild(row);
  }

  function addFaqRow(data = {}) {
    const row = document.createElement("div");
    row.className = "panel-card";
    row.style.padding = "0.85rem";
    row.style.marginBottom = "0.6rem";
    row.innerHTML = `
      <div style="display:grid;grid-template-columns:1fr auto;gap:0.5rem;margin-bottom:0.45rem">
        <input type="text" class="faq-q" placeholder="Savol..." value="${escapeHtml(data.q_uz || "")}">
        <button type="button" class="btn btn-sm btn-danger remove-row-btn">✕</button>
      </div>
      <input type="text" class="faq-a" placeholder="Javob..." value="${escapeHtml(data.a_uz || "")}">
    `;
    row.querySelector(".remove-row-btn").addEventListener("click", () => row.remove());
    faqList.appendChild(row);
  }

  document.getElementById("addFeatureRowBtn")?.addEventListener("click", () => addFeatureRow());
  document.getElementById("addMetricRowBtn")?.addEventListener("click", () => addMetricRow());
  document.getElementById("addFaqRowBtn")?.addEventListener("click", () => addFaqRow());

  function openBotModal(bot = null) {
    botForm.reset();
    featuresList.innerHTML = "";
    metricsList.innerHTML = "";
    faqList.innerHTML = "";

    document.getElementById("botModalTitle").textContent = bot
      ? `Botni tahrirlash: ${bot.name}`
      : "➕ Yangi PRO Bot qo'shish";

    document.getElementById("editBotId").value = bot ? bot.id : "";
    document.getElementById("botName").value = bot ? bot.name : "";
    document.getElementById("botSlug").value = bot ? bot.slug : "";
    document.getElementById("botTgUsername").value = bot ? bot.telegram_username : "@";
    document.getElementById("botTgUrl").value = bot ? bot.telegram_url : "";
    document.getElementById("botCategory").value = bot ? bot.category : "automation";
    document.getElementById("botStatus").value = bot ? bot.status : "active";
    document.getElementById("botEmoji").value = bot ? bot.icon_emoji : "🤖";
    document.getElementById("botImageUrl").value = bot ? (bot.image_url || "") : "";
    const prevImg = document.getElementById("botImagePreview");
    if (prevImg) {
      if (bot && bot.image_url) {
        prevImg.src = bot.image_url;
        prevImg.style.display = "block";
      } else {
        prevImg.src = "";
        prevImg.style.display = "none";
      }
    }
    const fileInput = document.getElementById("botImageFile");
    if (fileInput) fileInput.value = "";
    document.getElementById("botColor").value = bot ? bot.accent_color : "#0EA5E9";
    document.getElementById("botBadge").value = bot ? bot.badge_text : "PRO";
    document.getElementById("botSortOrder").value = bot ? bot.sort_order : 10;
    document.getElementById("botFeatured").checked = bot ? !!bot.is_featured : true;
    document.getElementById("botPublished").checked = bot ? !!bot.is_published : true;

    document.getElementById("botPriceUz").value = bot ? bot.price_label_uz : "24/7 Xizmat";
    document.getElementById("botPriceRu").value = bot ? bot.price_label_ru : "";
    document.getElementById("botPriceEn").value = bot ? bot.price_label_en : "";

    document.getElementById("botTaglineUz").value = bot ? bot.tagline_uz : "";
    document.getElementById("botTaglineRu").value = bot ? bot.tagline_ru : "";
    document.getElementById("botTaglineEn").value = bot ? bot.tagline_en : "";

    document.getElementById("botDescUz").value = bot ? bot.description_uz : "";
    document.getElementById("botDescRu").value = bot ? bot.description_ru : "";
    document.getElementById("botDescEn").value = bot ? bot.description_en : "";

    document.getElementById("botTechStack").value = bot ? (bot.tech_stack || []).join(", ") : "Python 3.12, Aiogram 3.x, SQLite";

    const arch = (bot && bot.architecture) || {};
    document.getElementById("archUptime").value = arch.uptime || "99.9%";
    document.getElementById("archLatency").value = arch.response_time || "< 120ms";
    document.getElementById("archDeploy").value = arch.deployment || "Docker / VPS";
    document.getElementById("archIntegrations").value = arch.integrations || "Telegram Bot API";
    document.getElementById("archSecurityUz").value = arch.security_notes_uz || "";

    if (bot && bot.features && bot.features.length) {
      bot.features.forEach(addFeatureRow);
    } else {
      addFeatureRow({ icon: "⚡", title_uz: "", desc_uz: "" });
    }

    if (bot && bot.metrics && bot.metrics.length) {
      bot.metrics.forEach(addMetricRow);
    } else {
      addMetricRow({ value: "24/7", label_uz: "Avtonom ish" });
    }

    if (bot && bot.faq && bot.faq.length) {
      bot.faq.forEach(addFaqRow);
    }

    botModal.classList.add("open");
  }

  document.getElementById("openAddBotBtn")?.addEventListener("click", () => openBotModal(null));
  document.getElementById("closeBotModal")?.addEventListener("click", () => botModal.classList.remove("open"));

  document.getElementById("botImageFile")?.addEventListener("change", async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const formData = new FormData();
    formData.append("file", file);
    try {
      const res = await fetch("/api/admin/upload-image", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Yuklashda xatolik");
      document.getElementById("botImageUrl").value = data.image_url;
      const prevImg = document.getElementById("botImagePreview");
      if (prevImg) {
        prevImg.src = data.image_url;
        prevImg.style.display = "block";
      }
      showToast("Rasm yuklandi!");
    } catch (err) {
      showToast(err.message, true);
    }
  });

  async function refreshBotsTable() {
    const res = await fetch("/api/admin/bots");
    if (!res.ok) return;
    const data = await res.json();
    botsCache = data.items || [];
    const tbody = document.getElementById("adminBotsTbody");
    if (!tbody) return;
    tbody.innerHTML = botsCache
      .map(
        (b) => `
      <tr>
        <td>
          <div style="display:flex;align-items:center;gap:0.65rem">
            <div class="bot-icon" style="width:38px;height:38px;border-radius:10px;font-size:1.2rem">
              ${b.image_url ? `<img src="${escapeHtml(b.image_url)}" alt="${escapeHtml(b.name)}" />` : escapeHtml(b.icon_emoji)}
            </div>
            <div>
              <strong>${escapeHtml(b.name)}</strong>
              <div class="mono" style="font-size:0.78rem;color:var(--accent-blue)">${escapeHtml(b.telegram_username)}</div>
            </div>
          </div>
        </td>
        <td><span class="tech-tag">${escapeHtml(b.category)}</span></td>
        <td>
          <button type="button" class="btn btn-sm ${b.is_published ? "btn-emerald" : "btn-secondary"}" data-toggle-bot="${b.id}" data-field="is_published">
            ${b.is_published ? "Saytda" : "Yashirin"}
          </button>
        </td>
        <td>
          <button type="button" class="btn btn-sm ${b.is_featured ? "btn-primary" : "btn-secondary"}" data-toggle-bot="${b.id}" data-field="is_featured">
            ${b.is_featured ? "⭐ TOP" : "Oddiy"}
          </button>
        </td>
        <td>
          <div style="display:flex;gap:0.45rem">
            <a class="btn btn-sm btn-secondary" href="/bots/${encodeURIComponent(b.slug)}" target="_blank">Ko'rish</a>
            <button type="button" class="btn btn-sm btn-secondary" data-edit-bot="${b.id}">Tahrirlash</button>
            <button type="button" class="btn btn-sm btn-danger" data-delete-bot="${b.id}">O'chirish</button>
          </div>
        </td>
      </tr>`
      )
      .join("");
    const totalEl = document.getElementById("statTotalBots");
    if (totalEl) totalEl.textContent = botsCache.length;
  }

  botForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const editId = document.getElementById("editBotId").value;

    const features = [];
    featuresList.querySelectorAll(".panel-card").forEach((row) => {
      const title = row.querySelector(".feat-title").value.trim();
      const desc = row.querySelector(".feat-desc").value.trim();
      const icon = row.querySelector(".feat-icon").value.trim() || "✨";
      if (title) {
        features.push({
          icon,
          title_uz: title,
          title_ru: title,
          title_en: title,
          desc_uz: desc,
          desc_ru: desc,
          desc_en: desc,
        });
      }
    });

    const metrics = [];
    metricsList.querySelectorAll("div").forEach((row) => {
      const val = row.querySelector(".metric-val")?.value.trim();
      const label = row.querySelector(".metric-label")?.value.trim();
      if (val && label) {
        metrics.push({
          value: val,
          label_uz: label,
          label_ru: label,
          label_en: label,
        });
      }
    });

    const faq = [];
    faqList.querySelectorAll(".panel-card").forEach((row) => {
      const q = row.querySelector(".faq-q").value.trim();
      const a = row.querySelector(".faq-a").value.trim();
      if (q && a) {
        faq.push({ q_uz: q, q_ru: q, q_en: q, a_uz: a, a_ru: a, a_en: a });
      }
    });

    const techStack = document
      .getElementById("botTechStack")
      .value.split(",")
      .map((s) => s.trim())
      .filter(Boolean);

    const secUz = document.getElementById("archSecurityUz").value.trim();

    const payload = {
      name: document.getElementById("botName").value.trim(),
      slug: document.getElementById("botSlug").value.trim() || null,
      telegram_username: document.getElementById("botTgUsername").value.trim(),
      telegram_url: document.getElementById("botTgUrl").value.trim(),
      category: document.getElementById("botCategory").value,
      status: document.getElementById("botStatus").value,
      icon_emoji: document.getElementById("botEmoji").value.trim() || "🤖",
      image_url: document.getElementById("botImageUrl").value.trim(),
      accent_color: document.getElementById("botColor").value.trim() || "#0EA5E9",
      badge_text: document.getElementById("botBadge").value.trim() || "PRO",
      sort_order: Number(document.getElementById("botSortOrder").value || 100),
      is_featured: document.getElementById("botFeatured").checked,
      is_published: document.getElementById("botPublished").checked,
      price_label_uz: document.getElementById("botPriceUz").value.trim() || "Kelishilgan",
      price_label_ru: document.getElementById("botPriceRu").value.trim(),
      price_label_en: document.getElementById("botPriceEn").value.trim(),
      tagline_uz: document.getElementById("botTaglineUz").value.trim(),
      tagline_ru: document.getElementById("botTaglineRu").value.trim(),
      tagline_en: document.getElementById("botTaglineEn").value.trim(),
      description_uz: document.getElementById("botDescUz").value.trim(),
      description_ru: document.getElementById("botDescRu").value.trim(),
      description_en: document.getElementById("botDescEn").value.trim(),
      tech_stack: techStack,
      features,
      metrics,
      faq,
      architecture: {
        uptime: document.getElementById("archUptime").value.trim() || "99.9%",
        response_time: document.getElementById("archLatency").value.trim() || "< 120ms",
        deployment: document.getElementById("archDeploy").value.trim() || "Docker / VPS",
        integrations: document.getElementById("archIntegrations").value.trim() || "Telegram Bot API",
        security_notes_uz: secUz,
        security_notes_ru: secUz,
        security_notes_en: secUz,
      },
    };

    const url = editId ? `/api/admin/bots/${editId}` : "/api/admin/bots";
    const method = editId ? "PUT" : "POST";

    try {
      const res = await fetch(url, {
        method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Saqlashda xatolik");
      botModal.classList.remove("open");
      showToast(editId ? "Bot yangilandi!" : "Yangi bot qo'shildi!");
      await refreshBotsTable();
    } catch (err) {
      showToast(err.message, true);
    }
  });

  // Table Actions (Edit, Toggle, Delete)
  document.addEventListener("click", async (e) => {
    const editBtn = e.target.closest("[data-edit-bot]");
    if (editBtn) {
      const id = Number(editBtn.getAttribute("data-edit-bot"));
      const found = botsCache.find((b) => b.id === id);
      if (found) openBotModal(found);
      return;
    }

    const toggleBtn = e.target.closest("[data-toggle-bot]");
    if (toggleBtn) {
      const id = toggleBtn.getAttribute("data-toggle-bot");
      const field = toggleBtn.getAttribute("data-field");
      const res = await fetch(`/api/admin/bots/${id}/toggle?field=${field}`, { method: "PATCH" });
      if (res.ok) {
        showToast("Holat yangilandi");
        await refreshBotsTable();
      }
      return;
    }

    const delBtn = e.target.closest("[data-delete-bot]");
    if (delBtn) {
      if (!confirm("Rostdan ham bu botni o'chirmoqchimisiz?")) return;
      const id = delBtn.getAttribute("data-delete-bot");
      const res = await fetch(`/api/admin/bots/${id}`, { method: "DELETE" });
      if (res.ok) {
        showToast("Bot o'chirildi");
        await refreshBotsTable();
      }
      return;
    }

    const saveOrderBtn = e.target.closest("[data-save-order]");
    if (saveOrderBtn) {
      const id = saveOrderBtn.getAttribute("data-save-order");
      const row = saveOrderBtn.closest("tr");
      const status = row.querySelector(".order-status-select").value;
      const notes = row.querySelector(".order-notes-input").value;
      const res = await fetch(`/api/admin/orders/${id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ status, admin_notes: notes }),
      });
      if (res.ok) showToast("Buyurtma holati saqlandi!");
      return;
    }

    const delOrderBtn = e.target.closest("[data-delete-order]");
    if (delOrderBtn) {
      if (!confirm("Buyurtmani o'chirish?")) return;
      const id = delOrderBtn.getAttribute("data-delete-order");
      const res = await fetch(`/api/admin/orders/${id}`, { method: "DELETE" });
      if (res.ok) {
        delOrderBtn.closest("tr").remove();
        showToast("Buyurtma o'chirildi");
      }
    }
  });

  // Settings & Password Forms
  document.getElementById("settingsForm")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const payload = {
      brand_name: document.getElementById("setBrandName").value,
      owner_telegram: document.getElementById("setOwnerTg").value,
      support_channel: document.getElementById("setSupportChannel").value,
      hero_uptime: document.getElementById("setUptime").value,
      hero_response: document.getElementById("setLatency").value,
    };
    const res = await fetch("/api/admin/settings", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (res.ok) showToast("Sozlamalar saqlandi!");
    else showToast("Sozlamalarni saqlashda xatolik", true);
  });

  document.getElementById("passwordForm")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const payload = {
      current_password: document.getElementById("curPassword").value,
      new_password: document.getElementById("newPassword").value,
    };
    const res = await fetch("/api/admin/change-password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (res.ok) {
      e.target.reset();
      showToast("Admin paroli yangilandi!");
    } else {
      showToast(data.detail || "Parol xato", true);
    }
  });
})();
