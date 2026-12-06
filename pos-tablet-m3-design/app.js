(() => {
  const fmt = (n) => 'Rp ' + Math.round(n).toLocaleString('id-ID');
  const parseRp = (str) => parseInt(String(str).replace(/[^\d]/g, ''), 10) || 0;

  const cashiers = [
    { id: 'rina', name: 'Rina Sari', role: 'Kasir Senior', initials: 'RS', pin: '123456' },
    { id: 'budi', name: 'Budi Santoso', role: 'Barista & Kasir', initials: 'BS', pin: '123456' },
    { id: 'sari', name: 'Sari Dewi', role: 'Supervisor Shift', initials: 'SD', pin: '123456' },
  ];

  // Crisp inline SVG product artwork (zero emojis)
  const artSvg = (type) => {
    const map = {
      coffee: `<svg width="56" height="56" viewBox="0 0 64 64" fill="none"><rect x="16" y="18" width="28" height="32" rx="6" fill="#006B5B" fill-opacity=".16" stroke="#006B5B" stroke-width="2.5"/><path d="M44 24h5a5 5 0 010 10h-5" stroke="#006B5B" stroke-width="2.5" stroke-linecap="round"/><path d="M22 12c0 3 2 3 2 6M30 10c0 3 2 3 2 6M38 12c0 3 2 3 2 6" stroke="#4A635D" stroke-width="2.2" stroke-linecap="round"/><path d="M12 52h36" stroke="#006B5B" stroke-width="2.5" stroke-linecap="round"/></svg>`,
      iced: `<svg width="56" height="56" viewBox="0 0 64 64" fill="none"><path d="M20 18h24l-3 34H23l-3-34z" fill="#7D5700" fill-opacity=".15" stroke="#7D5700" stroke-width="2.5" stroke-linejoin="round"/><path d="M17 18h30" stroke="#7D5700" stroke-width="2.5" stroke-linecap="round"/><path d="M35 18l5-10" stroke="#006B5B" stroke-width="2.5" stroke-linecap="round"/><rect x="25" y="26" width="8" height="8" rx="2" stroke="#7D5700" stroke-width="2"/><rect x="31" y="36" width="8" height="8" rx="2" stroke="#7D5700" stroke-width="2"/></svg>`,
      tea: `<svg width="56" height="56" viewBox="0 0 64 64" fill="none"><path d="M18 22h28l-2.5 28a4 4 0 01-4 3.5h-15a4 4 0 01-4-3.5L18 22z" fill="#006B5B" fill-opacity=".16" stroke="#006B5B" stroke-width="2.5"/><path d="M32 30c-5 0-8 4-8 8 5 0 8-4 8-8zm0 0c5 0 8 4 8 8-5 0-8-4-8-8z" fill="#006B5B" fill-opacity=".35" stroke="#006B5B" stroke-width="2"/></svg>`,
      food: `<svg width="56" height="56" viewBox="0 0 64 64" fill="none"><ellipse cx="32" cy="40" rx="22" ry="11" fill="#7D5700" fill-opacity=".14" stroke="#7D5700" stroke-width="2.5"/><path d="M18 36c3-9 25-9 28 0" stroke="#7D5700" stroke-width="2.5" stroke-linecap="round"/><circle cx="28" cy="34" r="2.5" fill="#006B5B"/><circle cx="37" cy="35" r="2.5" fill="#006B5B"/></svg>`,
      pastry: `<svg width="56" height="56" viewBox="0 0 64 64" fill="none"><path d="M12 40c4-14 14-20 20-20s16 6 20 20c-6 4-14 6-20 6s-14-2-20-6z" fill="#7D5700" fill-opacity=".18" stroke="#7D5700" stroke-width="2.5" stroke-linejoin="round"/><path d="M24 22l-3 22M40 22l3 22" stroke="#7D5700" stroke-width="2" stroke-linecap="round"/></svg>`,
    };
    return map[type] || map.coffee;
  };

  const state = {
    page: 'login',
    activeCashier: cashiers[0],
    openingCash: 500000,
    pinInput: '',
    orderCounter: 148,
    orderType: 'Dine-In',
    table: 'Meja 04',
    category: 'Semua',
    searchQuery: '',
    promoActive: false,
    payMethod: 'Tunai',
    cashGiven: 150000,
    qrisConfirmed: false,
    splitCash: 50000,
    historyStatus: 'Semua',
    historyQuery: '',
    selectedTxId: 'KSR-0147',
    invFilter: 'Semua',
    invQuery: '',
    actualCash: 845000,
    products: [
      { id: 'p1', name: 'Kopi Susu Gula Aren', cat: 'Kopi', price: 28000, stock: 24, available: true, configurable: true, art: 'iced' },
      { id: 'p2', name: 'Americano Arabika', cat: 'Kopi', price: 24000, stock: 30, available: true, configurable: true, art: 'coffee' },
      { id: 'p3', name: 'Caffe Latte', cat: 'Kopi', price: 32000, stock: 18, available: true, configurable: true, art: 'coffee' },
      { id: 'p4', name: 'Matcha Oat Latte', cat: 'Non-Kopi', price: 36000, stock: 3, available: true, configurable: true, art: 'tea' },
      { id: 'p5', name: 'Cokelat Signature', cat: 'Non-Kopi', price: 32000, stock: 15, available: true, configurable: true, art: 'iced' },
      { id: 'p6', name: 'Lychee Iced Tea', cat: 'Non-Kopi', price: 26000, stock: 12, available: true, configurable: false, art: 'tea' },
      { id: 'p7', name: 'Nasi Goreng Kampung', cat: 'Makanan', price: 42000, stock: 10, available: true, configurable: false, art: 'food' },
      { id: 'p8', name: 'Chicken Katsu Curry', cat: 'Makanan', price: 48000, stock: 2, available: true, configurable: false, art: 'food' },
      { id: 'p9', name: 'Butter Croissant', cat: 'Pastry', price: 25000, stock: 8, available: true, configurable: false, art: 'pastry' },
      { id: 'p10', name: 'Pain au Chocolat', cat: 'Pastry', price: 29000, stock: 0, available: false, configurable: false, art: 'pastry' },
    ],
    cart: [
      { key: 'p1-Es-Regular-Normal', productId: 'p1', name: 'Kopi Susu Gula Aren', mod: 'Es • Regular • Gula Normal', unitPrice: 28000, qty: 2 },
      { key: 'p9', productId: 'p9', name: 'Butter Croissant', mod: 'Dipanaskan', unitPrice: 25000, qty: 1 },
      { key: 'p4-Es-Large-Oat', productId: 'p4', name: 'Matcha Oat Latte', mod: 'Es • Large • Sedikit Gula', unitPrice: 42000, qty: 1 },
    ],
    transactions: [
      {
        id: 'KSR-0147', time: '08:08', cashier: 'Rina Sari', type: 'Dine-In • Meja 02', method: 'QRIS', status: 'Lunas',
        items: [
          { name: 'Caffe Latte (Es, Regular)', qty: 2, price: 32000 },
          { name: 'Butter Croissant', qty: 1, price: 25000 },
        ],
        subtotal: 89000, discount: 0, tax: 8900, total: 97900, paid: 97900, change: 0
      },
      {
        id: 'KSR-0146', time: '07:54', cashier: 'Rina Sari', type: 'Takeaway', method: 'Tunai', status: 'Lunas',
        items: [
          { name: 'Kopi Susu Gula Aren (Es)', qty: 3, price: 28000 },
          { name: 'Nasi Goreng Kampung', qty: 2, price: 42000 },
        ],
        subtotal: 168000, discount: 0, tax: 16800, total: 184800, paid: 200000, change: 15200
      },
      {
        id: 'KSR-0145', time: '07:39', cashier: 'Rina Sari', type: 'Dine-In • Meja 06', method: 'QRIS', status: 'Pending',
        items: [
          { name: 'Chicken Katsu Curry', qty: 1, price: 48000 },
          { name: 'Lychee Iced Tea', qty: 1, price: 26000 },
        ],
        subtotal: 74000, discount: 0, tax: 7400, total: 81400, paid: 0, change: 0
      },
      {
        id: 'KSR-0144', time: '07:22', cashier: 'Rina Sari', type: 'Takeaway', method: 'Tunai', status: 'Lunas',
        items: [
          { name: 'Americano Arabika (Panas)', qty: 2, price: 24000 },
          { name: 'Cokelat Signature (Es)', qty: 3, price: 32000 },
        ],
        subtotal: 144000, discount: 0, tax: 14400, total: 158400, paid: 160000, change: 1600
      },
      {
        id: 'KSR-0143', time: '07:10', cashier: 'Rina Sari', type: 'Takeaway', method: 'Kartu', status: 'Batal',
        items: [{ name: 'Matcha Oat Latte', qty: 1, price: 36000 }],
        subtotal: 36000, discount: 0, tax: 3600, total: 39600, paid: 0, change: 0
      },
    ],
  };

  // Calculations
  const calcCart = () => {
    const subtotal = state.cart.reduce((s, i) => s + i.unitPrice * i.qty, 0);
    const discount = state.promoActive ? Math.round(subtotal * 0.1) : 0;
    const tax = Math.round((subtotal - discount) * 0.1);
    const total = subtotal - discount + tax;
    const count = state.cart.reduce((s, i) => s + i.qty, 0);
    return { subtotal, discount, tax, total, count };
  };

  // Toast / Snackbar
  let snackbarTimer;
  const showSnackbar = (text, undoFn = null) => {
    const el = document.getElementById('snackbar');
    const txt = document.getElementById('snackbarText');
    const undo = document.getElementById('snackbarUndo');
    txt.textContent = text;
    if (undoFn) {
      undo.style.display = 'inline';
      undo.onclick = () => { undoFn(); el.classList.remove('show'); };
    } else {
      undo.style.display = 'none';
    }
    el.classList.add('show');
    clearTimeout(snackbarTimer);
    snackbarTimer = setTimeout(() => el.classList.remove('show'), 3600);
  };

  // Modal helpers
  const openModal = (html) => {
    document.getElementById('modalContent').innerHTML = html;
    document.getElementById('modalBackdrop').classList.add('open');
  };
  const closeModal = () => {
    document.getElementById('modalBackdrop').classList.remove('open');
  };
  document.getElementById('modalBackdrop').addEventListener('click', (e) => {
    if (e.target.id === 'modalBackdrop') closeModal();
  });

  // Navigation
  const goToPage = (page) => {
    state.page = page;
    document.querySelectorAll('.screen').forEach((s) => s.classList.remove('active'));
    document.getElementById(`screen-${page}`)?.classList.add('active');

    const showNav = page !== 'login';
    document.getElementById('navRail').classList.toggle('hidden', !showNav);
    document.getElementById('navBottom').classList.toggle('hidden', !showNav);

    const activeNavKey = page === 'checkout' ? 'pos' : page;
    document.querySelectorAll('[data-nav]').forEach((b) => {
      b.classList.toggle('active', b.dataset.nav === activeNavKey);
    });
    document.querySelectorAll('[data-page-jump]').forEach((b) => {
      b.classList.toggle('active', b.dataset.pageJump === page);
    });

    if (page === 'pos') renderPos();
    if (page === 'checkout') renderCheckout();
    if (page === 'history') renderHistory();
    if (page === 'products') renderProducts();
    if (page === 'shift') renderShift();
  };

  // =========================================================
  // PAGE 1: LOGIN & BUKA SHIFT
  // =========================================================
  const renderLogin = () => {
    const list = document.getElementById('cashierList');
    list.innerHTML = cashiers.map((c) => `
      <button class="cashier-card ${c.id === state.activeCashier.id ? 'active' : ''}" data-cashier="${c.id}">
        <span class="cashier-avatar">${c.initials}</span>
        <div style="flex:1;">
          <div style="font-weight:600; font-size:15px;">${c.name}</div>
          <div style="font-size:12px; opacity:.82;">${c.role}</div>
        </div>
        ${c.id === state.activeCashier.id ? '<span class="m3-badge badge-success">Dipilih</span>' : ''}
      </button>
    `).join('');

    list.querySelectorAll('[data-cashier]').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.activeCashier = cashiers.find((c) => c.id === btn.dataset.cashier);
        state.pinInput = '';
        document.getElementById('pinError').textContent = '';
        renderLogin();
      });
    });

    document.getElementById('pinPromptSub').textContent = `Kasir: ${state.activeCashier.name} • Demo PIN: 123456`;
    document.getElementById('lockShiftBtn').textContent = state.activeCashier.initials;
    document.getElementById('activeShiftChip').textContent = `Shift Pagi • ${state.activeCashier.name.split(' ')[0]}`;
    renderPinDots();
  };

  const renderPinDots = (isError = false) => {
    const dots = document.querySelectorAll('#pinDots .pin-dot');
    dots.forEach((d, idx) => {
      d.classList.toggle('filled', idx < state.pinInput.length && !isError);
      d.classList.toggle('error', isError);
    });
  };

  document.getElementById('pinNumpad').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-pin]');
    if (!btn) return;
    const val = btn.dataset.pin;
    document.getElementById('pinError').textContent = '';
    if (val === 'back') {
      state.pinInput = state.pinInput.slice(0, -1);
    } else if (val === 'demo') {
      state.pinInput = '123456';
    } else if (state.pinInput.length < 6) {
      state.pinInput += val;
    }
    renderPinDots();
  });

  document.getElementById('unlockShiftBtn').addEventListener('click', () => {
    state.openingCash = parseRp(document.getElementById('openingCashInput').value) || 500000;
    if (state.pinInput.length < 6) {
      document.getElementById('pinError').textContent = 'Masukkan 6 digit PIN kasir terlebih dahulu.';
      renderPinDots(true);
      return;
    }
    if (state.pinInput !== state.activeCashier.pin) {
      document.getElementById('pinError').textContent = 'PIN salah. Gunakan 123456 untuk demo.';
      renderPinDots(true);
      state.pinInput = '';
      return;
    }
    showSnackbar(`Shift Pagi dibuka oleh ${state.activeCashier.name}`);
    goToPage('pos');
  });

  // =========================================================
  // PAGE 2: KASIR / POS UTAMA
  // =========================================================
  const categories = ['Semua', 'Kopi', 'Non-Kopi', 'Makanan', 'Pastry'];

  const renderPos = () => {
    // Chips
    const chipRow = document.getElementById('categoryChips');
    chipRow.innerHTML = categories.map((cat) => `
      <button class="m3-chip ${state.category === cat ? 'active' : ''}" data-cat="${cat}">${cat}</button>
    `).join('');
    chipRow.querySelectorAll('[data-cat]').forEach((b) => {
      b.addEventListener('click', () => { state.category = b.dataset.cat; renderPos(); });
    });

    // Products
    const q = state.searchQuery.trim().toLowerCase();
    const filtered = state.products.filter((p) => {
      const matchCat = state.category === 'Semua' || p.cat === state.category;
      const matchQ = !q || p.name.toLowerCase().includes(q) || p.cat.toLowerCase().includes(q);
      return matchCat && matchQ;
    });

    const grid = document.getElementById('productGrid');
    if (!filtered.length) {
      grid.innerHTML = `<div class="cart-empty" style="grid-column: 1 / -1;"><strong>Menu tidak ditemukan</strong><span>Coba kata kunci lain atau ubah kategori.</span></div>`;
    } else {
      grid.innerHTML = filtered.map((p) => {
        const qtyInCart = state.cart.filter((i) => i.productId === p.id).reduce((s, i) => s + i.qty, 0);
        const disabled = !p.available || p.stock <= 0;
        const stockBadge = disabled
          ? `<span class="m3-badge badge-error product-stock-tag">Habis</span>`
          : p.stock <= 5
            ? `<span class="m3-badge badge-warn product-stock-tag">Sisa ${p.stock}</span>`
            : '';
        return `
          <button class="product-card ${qtyInCart ? 'in-cart' : ''} ${disabled ? 'disabled' : ''}" data-pid="${p.id}" ${disabled ? 'disabled' : ''}>
            <div class="product-thumb">
              ${artSvg(p.art)}
              ${qtyInCart ? `<span class="product-qty-pill tabular">${qtyInCart}</span>` : ''}
              ${stockBadge}
            </div>
            <div class="product-name">${p.name}</div>
            <div class="product-meta">
              <span class="product-price tabular">${fmt(p.price)}</span>
              <span style="font-size:12px; color:var(--md-on-surface-variant);">${p.cat}</span>
            </div>
          </button>
        `;
      }).join('');

      grid.querySelectorAll('[data-pid]').forEach((card) => {
        card.addEventListener('click', () => {
          const prod = state.products.find((x) => x.id === card.dataset.pid);
          if (!prod || !prod.available || prod.stock <= 0) return;
          if (prod.configurable) {
            openModifierModal(prod);
          } else {
            addToCart(prod, '', 0);
          }
        });
      });
    }

    renderCart();
  };

  const openModifierModal = (prod) => {
    let temp = 'Es';
    let size = 'Regular';
    let sugar = 'Normal';
    let oat = false;

    const renderMod = () => {
      const extra = (size === 'Large' ? 6000 : 0) + (oat ? 8000 : 0);
      openModal(`
        <div class="dialog-title">${prod.name}</div>
        <div>
          <div class="section-label">Suhu</div>
          <div class="mod-option-group">
            ${['Es', 'Panas'].map((v) => `<button class="m3-chip ${temp === v ? 'active' : ''}" data-m-temp="${v}">${v}</button>`).join('')}
          </div>
        </div>
        <div>
          <div class="section-label">Ukuran</div>
          <div class="mod-option-group">
            <button class="m3-chip ${size === 'Regular' ? 'active' : ''}" data-m-size="Regular">Regular</button>
            <button class="m3-chip ${size === 'Large' ? 'active' : ''}" data-m-size="Large">Large (+Rp 6.000)</button>
          </div>
        </div>
        <div>
          <div class="section-label">Tingkat Gula</div>
          <div class="mod-option-group">
            ${['Normal', 'Sedikit Gula', 'Tanpa Gula'].map((v) => `<button class="m3-chip ${sugar === v ? 'active' : ''}" data-m-sugar="${v}">${v}</button>`).join('')}
          </div>
        </div>
        <div>
          <div class="section-label">Tambahan</div>
          <div class="mod-option-group">
            <button class="m3-chip ${oat ? 'active' : ''}" data-m-oat="1">Ganti Oat Milk (+Rp 8.000)</button>
          </div>
        </div>
        <div class="dialog-actions">
          <button class="m3-btn m3-btn-outlined" id="modCancelBtn">Batal</button>
          <button class="m3-btn m3-btn-filled tabular" id="modConfirmBtn">Tambah • ${fmt(prod.price + extra)}</button>
        </div>
      `);

      document.querySelectorAll('[data-m-temp]').forEach((b) => b.onclick = () => { temp = b.dataset.mTemp; renderMod(); });
      document.querySelectorAll('[data-m-size]').forEach((b) => b.onclick = () => { size = b.dataset.mSize; renderMod(); });
      document.querySelectorAll('[data-m-sugar]').forEach((b) => b.onclick = () => { sugar = b.dataset.mSugar; renderMod(); });
      document.querySelector('[data-m-oat]').onclick = () => { oat = !oat; renderMod(); };
      document.getElementById('modCancelBtn').onclick = closeModal;
      document.getElementById('modConfirmBtn').onclick = () => {
        const modParts = [temp, size, sugar, oat ? 'Oat Milk' : ''].filter(Boolean);
        addToCart(prod, modParts.join(' • '), extra);
        closeModal();
      };
    };
    renderMod();
  };

  const addToCart = (prod, mod, extraPrice) => {
    const key = `${prod.id}-${mod}`;
    const existing = state.cart.find((i) => i.key === key);
    if (existing) {
      existing.qty += 1;
    } else {
      state.cart.push({ key, productId: prod.id, name: prod.name, mod, unitPrice: prod.price + extraPrice, qty: 1 });
    }
    renderPos();
  };

  const renderCart = () => {
    const { subtotal, discount, tax, total, count } = calcCart();
    document.getElementById('currentOrderId').textContent = `#KSR-0${state.orderCounter}`;
    document.getElementById('tableSelect').style.display = state.orderType === 'Dine-In' ? 'block' : 'none';
    document.getElementById('cartItemCountLabel').textContent = `${count} item`;
    document.getElementById('cartSubtotal').textContent = fmt(subtotal);
    document.getElementById('cartDiscountRow').style.display = state.promoActive ? 'flex' : 'none';
    document.getElementById('cartDiscount').textContent = '-' + fmt(discount);
    document.getElementById('cartTax').textContent = fmt(tax);
    document.getElementById('cartTotal').textContent = fmt(total);
    document.getElementById('promoToggleBtn').classList.toggle('active', state.promoActive);

    const payBtn = document.getElementById('goToCheckoutBtn');
    payBtn.textContent = count ? `Bayar ${fmt(total)}` : 'Pilih Menu';
    payBtn.disabled = count === 0;

    document.getElementById('compactCartCount').textContent = `${count} item`;
    document.getElementById('compactCartTotal').textContent = `Keranjang • ${fmt(total)}`;

    const list = document.getElementById('cartItemsList');
    if (!state.cart.length) {
      list.innerHTML = `<div class="cart-empty">
        <svg width="40" height="40" viewBox="0 0 24 24" fill="currentColor" style="opacity:.4;"><path d="M7 18c-1.1 0-1.99.9-1.99 2S5.9 22 7 22s2-.9 2-2-.9-2-2-2zM1 2v2h2l3.6 7.59-1.35 2.45c-.16.28-.25.61-.25.96 0 1.1.9 2 2 2h12v-2H7.42c-.14 0-.25-.11-.25-.25l.03-.12.9-1.63h7.45c.75 0 1.41-.41 1.75-1.03l3.58-6.49A1.003 1.003 0 0020 4H5.21l-.94-2H1zm16 16c-1.1 0-1.99.9-1.99 2s.89 2 1.99 2 2-.9 2-2-.9-2-2-2z"/></svg>
        <strong>Keranjang masih kosong</strong>
        <span style="font-size:13px;">Ketuk menu di sebelah kiri untuk menambahkan pesanan.</span>
      </div>`;
      return;
    }

    list.innerHTML = state.cart.map((item) => `
      <div class="cart-item">
        <div class="cart-item-top">
          <div>
            <div class="cart-item-name">${item.name}</div>
            ${item.mod ? `<div class="cart-item-mod">${item.mod}</div>` : ''}
          </div>
          <strong class="tabular" style="font-size:14px;">${fmt(item.unitPrice * item.qty)}</strong>
        </div>
        <div class="cart-item-bottom">
          <span class="tabular" style="font-size:12px; color:var(--md-on-surface-variant);">${fmt(item.unitPrice)} / pcs</span>
          <div class="stepper">
            <button class="stepper-btn" data-step="dec" data-key="${item.key}" aria-label="Kurangi jumlah">−</button>
            <span class="stepper-qty tabular">${item.qty}</span>
            <button class="stepper-btn" data-step="inc" data-key="${item.key}" aria-label="Tambah jumlah">+</button>
          </div>
        </div>
      </div>
    `).join('');

    list.querySelectorAll('[data-step]').forEach((b) => {
      b.addEventListener('click', () => {
        const idx = state.cart.findIndex((i) => i.key === b.dataset.key);
        if (idx === -1) return;
        if (b.dataset.step === 'inc') state.cart[idx].qty += 1;
        else {
          state.cart[idx].qty -= 1;
          if (state.cart[idx].qty <= 0) state.cart.splice(idx, 1);
        }
        renderPos();
      });
    });
  };

  document.getElementById('menuSearchInput').addEventListener('input', (e) => {
    state.searchQuery = e.target.value;
    renderPos();
  });

  document.querySelectorAll('[data-ordertype]').forEach((b) => {
    b.addEventListener('click', () => {
      state.orderType = b.dataset.ordertype;
      document.querySelectorAll('[data-ordertype]').forEach((x) => x.classList.toggle('active', x === b));
      renderCart();
    });
  });

  document.getElementById('tableSelect').addEventListener('change', (e) => {
    state.table = e.target.value;
  });

  document.getElementById('promoToggleBtn').addEventListener('click', () => {
    state.promoActive = !state.promoActive;
    renderCart();
  });

  document.getElementById('clearCartBtn').addEventListener('click', () => {
    if (!state.cart.length) return;
    const backup = [...state.cart];
    state.cart = [];
    renderPos();
    showSnackbar('Keranjang dikosongkan', () => { state.cart = backup; renderPos(); });
  });

  document.getElementById('saveDraftBtn').addEventListener('click', () => {
    if (!state.cart.length) return;
    showSnackbar(`Draft #KSR-0${state.orderCounter} tersimpan`);
  });

  document.getElementById('goToCheckoutBtn').addEventListener('click', () => {
    const { total } = calcCart();
    state.cashGiven = Math.ceil(total / 50000) * 50000;
    state.qrisConfirmed = false;
    document.getElementById('cartPane').classList.remove('sheet-open');
    goToPage('checkout');
  });

  document.getElementById('openCompactCartBtn').addEventListener('click', () => {
    document.getElementById('cartPane').classList.toggle('sheet-open');
  });

  // =========================================================
  // PAGE 3: PEMBAYARAN / CHECKOUT & PREVIEW STRUK
  // =========================================================
  const renderCheckout = () => {
    const { subtotal, discount, tax, total, count } = calcCart();
    const meta = `#KSR-0${state.orderCounter} • ${state.orderType}${state.orderType === 'Dine-In' ? ' • ' + state.table : ''}`;
    document.getElementById('checkoutOrderMeta').textContent = meta;
    document.getElementById('checkoutTotalDisplay').textContent = fmt(total);
    document.getElementById('checkoutItemSummary').textContent = `${count} item`;

    document.querySelectorAll('[data-method]').forEach((b) => {
      b.classList.toggle('active', b.dataset.method === state.payMethod);
    });

    const panel = document.getElementById('paymentMethodDetail');
    const completeBtn = document.getElementById('completePaymentBtn');

    if (state.payMethod === 'Tunai') {
      const change = state.cashGiven - total;
      const suggestions = [total, Math.ceil(total / 50000) * 50000, Math.ceil(total / 50000) * 50000 + 50000, 200000]
        .filter((v, i, a) => v >= total && a.indexOf(v) === i).slice(0, 4);

      panel.innerHTML = `
        <div class="cash-display">
          <div class="cash-box">
            <div class="cash-box-label">Uang Diterima</div>
            <div class="cash-box-val tabular">${fmt(state.cashGiven)}</div>
          </div>
          <div class="cash-box">
            <div class="cash-box-label">${change >= 0 ? 'Kembalian' : 'Kurang Bayar'}</div>
            <div class="cash-box-val tabular" style="color:${change >= 0 ? 'var(--md-primary)' : 'var(--md-error)'};">
              ${fmt(Math.abs(change))}
            </div>
          </div>
        </div>
        <div class="chip-row">
          ${suggestions.map((amt, idx) => `<button class="m3-chip tabular ${state.cashGiven === amt ? 'active' : ''}" data-cash-quick="${amt}">${idx === 0 ? 'Uang Pas' : fmt(amt)}</button>`).join('')}
        </div>
        <div class="numpad-grid" id="cashNumpad">
          ${['1','2','3','4','5','6','7','8','9','C','0','000'].map((k) => `<button class="numpad-key tabular ${k === 'C' ? 'action' : ''}" data-ck="${k}">${k}</button>`).join('')}
        </div>
      `;

      panel.querySelectorAll('[data-cash-quick]').forEach((b) => {
        b.onclick = () => { state.cashGiven = Number(b.dataset.cashQuick); renderCheckout(); };
      });
      panel.querySelectorAll('[data-ck]').forEach((b) => {
        b.onclick = () => {
          const k = b.dataset.ck;
          if (k === 'C') state.cashGiven = 0;
          else state.cashGiven = parseInt(String(state.cashGiven || '') + k, 10) || 0;
          renderCheckout();
        };
      });
      completeBtn.disabled = total === 0 || change < 0;
    } else if (state.payMethod === 'QRIS') {
      panel.innerHTML = `
        <div class="qris-box">
          <span class="m3-badge ${state.qrisConfirmed ? 'badge-success' : 'badge-warn'}">
            ${state.qrisConfirmed ? 'Pembayaran QRIS Terverifikasi' : 'Menunggu Scan Pelanggan • 04:42'}
          </span>
          <div class="qris-frame" aria-label="Kode QRIS Dinamis">
            <svg width="164" height="164" viewBox="0 0 21 21" fill="#171D1B">
              <path d="M0 0h7v7H0V0zm1 1v5h5V1H1zm1 1h3v3H2V2zm12-2h7v7h-7V0zm1 1v5h5V1h-5zm1 1h3v3h-3V2zM0 14h7v7H0v-7zm1 1v5h5v-5H1zm1 1h3v3H2v-3zm7-14h2v2H9V2zm3 0h1v3h-1V2zM9 6h2v2H9V6zm3 2h2v2h-2V8zM8 10h2v2H8v-2zm4 0h3v2h-3v-2zm4 0h2v2h-2v-2zm3 0h2v3h-2v-3zM9 13h2v2H9v-2zm3 1h3v2h-3v-2zm4 1h2v3h-2v-3zm3 2h2v4h-2v-4zM9 17h2v4H9v-4zm3 2h3v2h-3v-2z"/>
            </svg>
          </div>
          <div class="outlet-sub">Minta pelanggan scan QRIS di layar atau mesin EDC</div>
          ${!state.qrisConfirmed ? `<button class="m3-btn m3-btn-tonal" id="verifyQrisBtn">Cek Status Pembayaran</button>` : ''}
        </div>
      `;
      const vBtn = document.getElementById('verifyQrisBtn');
      if (vBtn) vBtn.onclick = () => { state.qrisConfirmed = true; renderCheckout(); };
      completeBtn.disabled = total === 0 || !state.qrisConfirmed;
    } else if (state.payMethod === 'Kartu') {
      panel.innerHTML = `
        <div class="qris-box">
          <span class="m3-badge badge-success">Terminal EDC Terhubung</span>
          <div style="font-size:15px; font-weight:500;">Tap atau masukkan kartu Debit / Kredit pada mesin EDC</div>
          <div class="outlet-sub tabular">Nominal dikirim ke EDC: ${fmt(total)}</div>
        </div>
      `;
      completeBtn.disabled = total === 0;
    } else {
      const remain = Math.max(0, total - state.splitCash);
      panel.innerHTML = `
        <div class="m3-field">
          <label class="section-label" for="splitCashInput">Bagian Tunai (Rp)</label>
          <input class="m3-input tabular" id="splitCashInput" type="text" value="${state.splitCash.toLocaleString('id-ID')}" />
        </div>
        <div class="cash-box">
          <div class="cash-box-label">Sisa Dibayar via QRIS</div>
          <div class="cash-box-val tabular" style="color:var(--md-primary);">${fmt(remain)}</div>
        </div>
      `;
      document.getElementById('splitCashInput').onchange = (e) => {
        state.splitCash = Math.min(total, parseRp(e.target.value));
        renderCheckout();
      };
      completeBtn.disabled = total === 0;
    }

    // Receipt Preview
    const changeVal = state.payMethod === 'Tunai' ? Math.max(0, state.cashGiven - total) : 0;
    const paidVal = state.payMethod === 'Tunai' ? state.cashGiven : total;
    document.getElementById('receiptPreview').innerHTML = `
      <div class="receipt-center">
        <strong>KOPI NUSANTARA KEMANG</strong><br/>
        Jl. Kemang Raya No. 42, Jakarta<br/>
        06 Des 2026 • 08:15 • Kasir: ${state.activeCashier.name.split(' ')[0]}
      </div>
      <div class="receipt-divider"></div>
      <div class="receipt-row"><span>Order</span><span>#KSR-0${state.orderCounter}</span></div>
      <div class="receipt-row"><span>Tipe</span><span>${state.orderType}${state.orderType === 'Dine-In' ? ' (' + state.table + ')' : ''}</span></div>
      <div class="receipt-divider"></div>
      ${state.cart.map((i) => `<div class="receipt-row"><span>${i.qty}x ${i.name}</span><span class="tabular">${fmt(i.unitPrice * i.qty)}</span></div>`).join('')}
      <div class="receipt-divider"></div>
      <div class="receipt-row"><span>Subtotal</span><span class="tabular">${fmt(subtotal)}</span></div>
      ${discount ? `<div class="receipt-row"><span>Promo Pagi</span><span class="tabular">-${fmt(discount)}</span></div>` : ''}
      <div class="receipt-row"><span>PB1 (10%)</span><span class="tabular">${fmt(tax)}</span></div>
      <div class="receipt-row"><strong>TOTAL</strong><strong class="tabular">${fmt(total)}</strong></div>
      <div class="receipt-divider"></div>
      <div class="receipt-row"><span>Metode</span><span>${state.payMethod}</span></div>
      <div class="receipt-row"><span>Dibayar</span><span class="tabular">${fmt(paidVal)}</span></div>
      <div class="receipt-row"><span>Kembalian</span><span class="tabular">${fmt(changeVal)}</span></div>
      <div class="receipt-divider"></div>
      <div class="receipt-center">Terima kasih telah berkunjung</div>
    `;
  };

  document.getElementById('payMethods').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-method]');
    if (!btn) return;
    state.payMethod = btn.dataset.method;
    renderCheckout();
  });

  document.getElementById('backToPosBtn').addEventListener('click', () => goToPage('pos'));

  document.getElementById('completePaymentBtn').addEventListener('click', () => {
    const { subtotal, discount, tax, total } = calcCart();
    const change = state.payMethod === 'Tunai' ? Math.max(0, state.cashGiven - total) : 0;
    const txId = `KSR-0${state.orderCounter}`;

    state.transactions.unshift({
      id: txId,
      time: '08:16',
      cashier: state.activeCashier.name,
      type: state.orderType === 'Dine-In' ? `Dine-In • ${state.table}` : 'Takeaway',
      method: state.payMethod,
      status: 'Lunas',
      items: state.cart.map((i) => ({ name: i.mod ? `${i.name} (${i.mod})` : i.name, qty: i.qty, price: i.unitPrice })),
      subtotal, discount, tax, total,
      paid: state.payMethod === 'Tunai' ? state.cashGiven : total,
      change,
    });
    state.selectedTxId = txId;
    state.orderCounter += 1;
    state.cart = [];
    state.promoActive = false;

    openModal(`
      <span class="m3-badge badge-success" style="align-self:flex-start;">Transaksi Berhasil</span>
      <div class="dialog-title">Pesanan #${txId} Lunas</div>
      <div class="cash-box">
        <div class="cash-box-label">Kembalian untuk Pelanggan</div>
        <div class="cash-box-val tabular" style="color:var(--md-primary);">${fmt(change)}</div>
      </div>
      <div class="outlet-sub">Struk telah dikirim ke printer thermal Bluetooth (EPSON TM-m30).</div>
      <div class="dialog-actions">
        <button class="m3-btn m3-btn-outlined" id="reprintAfterPay">Cetak Ulang</button>
        <button class="m3-btn m3-btn-filled" id="newOrderBtn">Transaksi Baru</button>
      </div>
    `);

    document.getElementById('reprintAfterPay').onclick = () => showSnackbar(`Mencetak ulang struk #${txId}...`);
    document.getElementById('newOrderBtn').onclick = () => { closeModal(); goToPage('pos'); };
  });

  // =========================================================
  // PAGE 4: RIWAYAT TRANSAKSI (ListDetailSceneStrategy)
  // =========================================================
  const statusBadge = (st) => {
    if (st === 'Lunas') return `<span class="m3-badge badge-success">Lunas</span>`;
    if (st === 'Pending') return `<span class="m3-badge badge-warn">Pending</span>`;
    return `<span class="m3-badge badge-error">Batal</span>`;
  };

  const renderHistory = () => {
    document.querySelectorAll('#historyStatusChips [data-status]').forEach((b) => {
      b.classList.toggle('active', b.dataset.status === state.historyStatus);
    });

    const q = state.historyQuery.trim().toLowerCase();
    const list = state.transactions.filter((tx) => {
      const mStatus = state.historyStatus === 'Semua' || tx.status === state.historyStatus;
      const mQ = !q || tx.id.toLowerCase().includes(q) || tx.method.toLowerCase().includes(q);
      return mStatus && mQ;
    });

    const listEl = document.getElementById('historyList');
    listEl.innerHTML = list.length
      ? list.map((tx) => `
          <button class="tx-row ${tx.id === state.selectedTxId ? 'active' : ''}" data-txid="${tx.id}">
            <div class="tx-top">
              <strong class="tabular">#${tx.id}</strong>
              ${statusBadge(tx.status)}
            </div>
            <div class="tx-top" style="font-size:13px; opacity:.85;">
              <span>${tx.time} • ${tx.method} • ${tx.type}</span>
              <strong class="tabular">${fmt(tx.total)}</strong>
            </div>
          </button>
        `).join('')
      : `<div class="cart-empty"><strong>Tidak ada transaksi</strong><span>Ubah filter status atau kata kunci.</span></div>`;

    listEl.querySelectorAll('[data-txid]').forEach((row) => {
      row.onclick = () => { state.selectedTxId = row.dataset.txid; renderHistory(); };
    });

    const selected = state.transactions.find((t) => t.id === state.selectedTxId) || list[0];
    const detailEl = document.getElementById('historyDetailPane');
    if (!selected) {
      detailEl.innerHTML = `<div class="cart-empty"><strong>Pilih transaksi di sebelah kiri</strong></div>`;
      return;
    }

    detailEl.innerHTML = `
      <div class="page-header">
        <div>
          <div class="page-title tabular">Pesanan #${selected.id}</div>
          <div class="outlet-sub">${selected.time} • Kasir: ${selected.cashier} • ${selected.type}</div>
        </div>
        ${statusBadge(selected.status)}
      </div>

      <div class="detail-card">
        <div class="section-label" style="margin:0;">Rincian Item</div>
        ${selected.items.map((i) => `
          <div class="shift-row">
            <span>${i.qty}x ${i.name}</span>
            <strong class="tabular">${fmt(i.qty * i.price)}</strong>
          </div>
        `).join('')}
        <div class="receipt-divider"></div>
        <div class="shift-row"><span>Subtotal</span><span class="tabular">${fmt(selected.subtotal)}</span></div>
        <div class="shift-row"><span>PB1 (10%)</span><span class="tabular">${fmt(selected.tax)}</span></div>
        <div class="shift-row strong"><span>Total (${selected.method})</span><span class="tabular">${fmt(selected.total)}</span></div>
      </div>

      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <button class="m3-btn m3-btn-tonal" id="reprintTxBtn">Cetak Ulang Struk</button>
        ${selected.status !== 'Batal' ? `<button class="m3-btn m3-btn-danger-outlined" id="refundTxBtn">Batalkan &amp; Refund</button>` : ''}
      </div>
    `;

    document.getElementById('reprintTxBtn').onclick = () => showSnackbar(`Mencetak ulang struk #${selected.id}`);
    const refBtn = document.getElementById('refundTxBtn');
    if (refBtn) {
      refBtn.onclick = () => {
        openModal(`
          <div class="dialog-title">Batalkan Pesanan #${selected.id}?</div>
          <div class="outlet-sub">Tindakan ini akan menandai pesanan sebesar <strong class="tabular">${fmt(selected.total)}</strong> (${selected.method}) sebagai dibatalkan dan mencatat refund pada laporan shift.</div>
          <div class="dialog-actions">
            <button class="m3-btn m3-btn-outlined" id="cancelRefundBtn">Batal</button>
            <button class="m3-btn m3-btn-danger-filled" id="confirmRefundBtn">Batalkan &amp; Refund</button>
          </div>
        `);
        document.getElementById('cancelRefundBtn').onclick = closeModal;
        document.getElementById('confirmRefundBtn').onclick = () => {
          const prevStatus = selected.status;
          selected.status = 'Batal';
          closeModal();
          renderHistory();
          showSnackbar(`Pesanan #${selected.id} dibatalkan`, () => {
            selected.status = prevStatus;
            renderHistory();
          });
        };
      };
    }
  };

  document.getElementById('historyStatusChips').addEventListener('click', (e) => {
    const b = e.target.closest('[data-status]');
    if (!b) return;
    state.historyStatus = b.dataset.status;
    renderHistory();
  });

  document.getElementById('historySearchInput').addEventListener('input', (e) => {
    state.historyQuery = e.target.value;
    renderHistory();
  });

  // =========================================================
  // PAGE 5: MANAJEMEN PRODUK & STOK
  // =========================================================
  const renderProducts = () => {
    document.querySelectorAll('#invFilterChips [data-inv-filter]').forEach((b) => {
      b.classList.toggle('active', b.dataset.invFilter === state.invFilter);
    });

    const q = state.invQuery.trim().toLowerCase();
    const list = state.products.filter((p) => {
      const mQ = !q || p.name.toLowerCase().includes(q) || p.cat.toLowerCase().includes(q);
      if (state.invFilter === 'Menipis') return mQ && p.available && p.stock > 0 && p.stock <= 5;
      if (state.invFilter === 'Habis') return mQ && (!p.available || p.stock === 0);
      return mQ;
    });

    const invEl = document.getElementById('inventoryList');
    if (!list.length) {
      invEl.innerHTML = `<div class="cart-empty" style="grid-column: 1 / -1;"><strong>Tidak ada produk pada filter ini</strong><span>Coba pilih filter Semua atau ubah pencarian.</span></div>`;
      return;
    }

    invEl.innerHTML = list.map((p) => `
      <div class="inv-card">
        <div class="inv-card-top">
          <div class="inv-card-info">
            <div class="inv-card-name">${p.name}</div>
            <div class="inv-card-meta">
              <span>${p.cat}</span>
              <span>•</span>
              <strong class="tabular" style="color:var(--md-primary);">${fmt(p.price)}</strong>
            </div>
          </div>
          ${!p.available || p.stock === 0
            ? `<span class="m3-badge badge-error">Habis</span>`
            : p.stock <= 5
              ? `<span class="m3-badge badge-warn">Menipis (${p.stock})</span>`
              : `<span class="m3-badge badge-neutral tabular">Stok ${p.stock}</span>`}
        </div>
        <div class="inv-card-bottom">
          <div class="stepper">
            <button class="stepper-btn" data-stock-dec="${p.id}" aria-label="Kurangi stok ${p.name}">−</button>
            <span class="stepper-qty tabular">${p.stock}</span>
            <button class="stepper-btn" data-stock-inc="${p.id}" aria-label="Tambah stok ${p.name}">+</button>
          </div>
          <div style="display:flex; align-items:center; gap:8px;">
            <span style="font-size:13px; color:var(--md-on-surface-variant);">${p.available ? 'Tersedia' : 'Nonaktif'}</span>
            <button class="switch-hit" data-toggle-avail="${p.id}" role="switch" aria-checked="${p.available}" aria-label="Ketersediaan ${p.name}">
              <span class="m3-switch ${p.available ? 'on' : ''}"></span>
            </button>
          </div>
        </div>
      </div>
    `).join('');

    invEl.querySelectorAll('[data-toggle-avail]').forEach((b) => {
      b.onclick = () => {
        const p = state.products.find((x) => x.id === b.dataset.toggleAvail);
        p.available = !p.available;
        if (p.available && p.stock === 0) p.stock = 5;
        renderProducts();
        showSnackbar(`${p.name} ditandai ${p.available ? 'Tersedia' : 'Habis'}`);
      };
    });
    invEl.querySelectorAll('[data-stock-inc]').forEach((b) => {
      b.onclick = () => {
        const p = state.products.find((x) => x.id === b.dataset.stockInc);
        p.stock += 5; p.available = true; renderProducts();
      };
    });
    invEl.querySelectorAll('[data-stock-dec]').forEach((b) => {
      b.onclick = () => {
        const p = state.products.find((x) => x.id === b.dataset.stockDec);
        p.stock = Math.max(0, p.stock - 1);
        if (p.stock === 0) p.available = false;
        renderProducts();
      };
    });
  };

  document.getElementById('invFilterChips').addEventListener('click', (e) => {
    const b = e.target.closest('[data-inv-filter]');
    if (!b) return;
    state.invFilter = b.dataset.invFilter;
    renderProducts();
  });

  document.getElementById('invSearchInput').addEventListener('input', (e) => {
    state.invQuery = e.target.value;
    renderProducts();
  });

  document.getElementById('addProductBtn').addEventListener('click', () => {
    openModal(`
      <div class="dialog-title">Tambah Menu Baru</div>
      <div class="m3-field">
        <label class="section-label" for="newProdName">Nama Menu</label>
        <input class="m3-input" id="newProdName" type="text" placeholder="Contoh: Es Kopi Pandan" />
      </div>
      <div class="m3-field">
        <label class="section-label" for="newProdPrice">Harga (Rp)</label>
        <input class="m3-input tabular" id="newProdPrice" type="text" value="30.000" />
      </div>
      <div class="dialog-actions">
        <button class="m3-btn m3-btn-outlined" id="cancelAddProd">Batal</button>
        <button class="m3-btn m3-btn-filled" id="saveAddProd">Simpan Menu</button>
      </div>
    `);
    document.getElementById('cancelAddProd').onclick = closeModal;
    document.getElementById('saveAddProd').onclick = () => {
      const name = document.getElementById('newProdName').value.trim();
      const price = parseRp(document.getElementById('newProdPrice').value);
      if (!name || price <= 0) return;
      state.products.unshift({
        id: 'p' + Date.now(), name, cat: 'Kopi', price, stock: 15, available: true, configurable: true, art: 'iced'
      });
      closeModal();
      renderProducts();
      showSnackbar(`Menu "${name}" ditambahkan ke katalog`);
    };
  });

  // =========================================================
  // PAGE 6: RINGKASAN & TUTUP SHIFT
  // =========================================================
  const renderShift = () => {
    const paidTxs = state.transactions.filter((t) => t.status === 'Lunas');
    const voidTxs = state.transactions.filter((t) => t.status === 'Batal');
    const cashTxs = paidTxs.filter((t) => t.method === 'Tunai');
    const qrisTxs = paidTxs.filter((t) => t.method === 'QRIS');
    const cardTxs = paidTxs.filter((t) => t.method === 'Kartu' || t.method === 'Split Bill');

    const cashSales = cashTxs.reduce((s, t) => s + t.total, 0);
    const qrisSales = qrisTxs.reduce((s, t) => s + t.total, 0);
    const cardSales = cardTxs.reduce((s, t) => s + t.total, 0);
    const expectedDrawer = state.openingCash + cashSales;
    const diff = state.actualCash - expectedDrawer;

    document.getElementById('shiftSummaryMeta').textContent = `Shift Pagi • ${state.activeCashier.name} • 07:00 – 15:00`;
    document.getElementById('shiftMetrics').innerHTML = `
      <div class="section-label" style="margin:0;">Ringkasan Keuangan Shift</div>
      <div class="shift-row"><span>Modal Awal Laci</span><span class="tabular">${fmt(state.openingCash)}</span></div>
      <div class="shift-row"><span>Penjualan Tunai (${cashTxs.length} trx)</span><span class="tabular">${fmt(cashSales)}</span></div>
      <div class="shift-row"><span>Penjualan QRIS (${qrisTxs.length} trx)</span><span class="tabular">${fmt(qrisSales)}</span></div>
      <div class="shift-row"><span>Kartu EDC &amp; Split (${cardTxs.length} trx)</span><span class="tabular">${fmt(cardSales)}</span></div>
      <div class="shift-row"><span>Total Penjualan Kotor</span><strong class="tabular">${fmt(cashSales + qrisSales + cardSales)}</strong></div>
      <div class="shift-row strong"><span>Ekspektasi Tunai di Laci</span><span class="tabular" style="color:var(--md-primary);">${fmt(expectedDrawer)}</span></div>
    `;

    document.getElementById('shiftBreakdown').innerHTML = `
      <div class="section-label" style="margin:0;">Statistik Operasional</div>
      <div class="shift-row"><span>Transaksi Lunas</span><strong class="tabular">${paidTxs.length} pesanan</strong></div>
      <div class="shift-row"><span>Transaksi Dibatalkan / Refund</span><span class="tabular">${voidTxs.length} pesanan</span></div>
      <div class="shift-row"><span>Rata-rata Nilai Pesanan</span><span class="tabular">${paidTxs.length ? fmt((cashSales + qrisSales + cardSales) / paidTxs.length) : 'Rp 0'}</span></div>
    `;

    const varBanner = document.getElementById('cashVarianceBanner');
    if (diff === 0) {
      varBanner.innerHTML = `<span class="m3-badge badge-success">Kas Sesuai — Selisih Rp 0</span>`;
    } else if (diff > 0) {
      varBanner.innerHTML = `<span class="m3-badge badge-warn tabular">Kas Lebih ${fmt(diff)} dari ekspektasi</span>`;
    } else {
      varBanner.innerHTML = `<span class="m3-badge badge-error tabular">Kas Kurang ${fmt(Math.abs(diff))} dari ekspektasi</span>`;
    }
  };

  document.getElementById('actualCashInput').addEventListener('input', (e) => {
    state.actualCash = parseRp(e.target.value);
    renderShift();
  });

  document.getElementById('closeShiftBtn').addEventListener('click', () => {
    openModal(`
      <div class="dialog-title">Tutup Shift Pagi Sekarang?</div>
      <div class="outlet-sub">Laporan shift akan dicetak dan layar akan kembali ke halaman Login Kasir untuk shift berikutnya.</div>
      <div class="dialog-actions">
        <button class="m3-btn m3-btn-outlined" id="cancelCloseShift">Batal</button>
        <button class="m3-btn m3-btn-filled" id="confirmCloseShift">Tutup Shift &amp; Cetak</button>
      </div>
    `);
    document.getElementById('cancelCloseShift').onclick = closeModal;
    document.getElementById('confirmCloseShift').onclick = () => {
      closeModal();
      state.pinInput = '';
      showSnackbar('Laporan Shift Pagi dicetak');
      goToPage('login');
      renderLogin();
    };
  });

  // =========================================================
  // GLOBAL CONTROLS & NAV
  // =========================================================
  document.querySelectorAll('[data-nav]').forEach((b) => {
    b.addEventListener('click', () => goToPage(b.dataset.nav));
  });
  document.getElementById('lockShiftBtn').addEventListener('click', () => {
    state.pinInput = '';
    goToPage('login');
    renderLogin();
  });

  document.querySelectorAll('[data-page-jump]').forEach((b) => {
    b.addEventListener('click', () => goToPage(b.dataset.pageJump));
  });

  document.querySelectorAll('[data-vp]').forEach((b) => {
    b.addEventListener('click', () => {
      document.getElementById('androidDevice').dataset.viewport = b.dataset.vp;
      document.querySelectorAll('[data-vp]').forEach((x) => x.classList.toggle('active', x === b));
    });
  });

  document.getElementById('themeToggleBtn').addEventListener('click', (e) => {
    const dev = document.getElementById('androidDevice');
    const next = dev.dataset.theme === 'light' ? 'dark' : 'light';
    dev.dataset.theme = next;
    e.target.textContent = next === 'light' ? 'Tema: Terang' : 'Tema: Gelap';
  });

  // Init
  renderLogin();
})();
