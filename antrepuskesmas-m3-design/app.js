(() => {
  const FASKES_NAME = "Puskesmas Kecamatan Tebet";

  const state = {
    currentScreen: "login",
    patients: [
      { id: "p1", name: "Budi Santoso", relation: "Diri Sendiri", bpjs: "0001 8492 03841", roleLabel: "Kepala Keluarga" },
      { id: "p2", name: "Siti Aminah", relation: "Ibu - 1 KK", bpjs: "0001 8492 03842", roleLabel: "Ibu • 1 KK" }
    ],
    dates: [
      { id: "today", chipLabel: "Hari Ini, 6 Des", fullLabel: "Minggu, 6 Des" },
      { id: "tomorrow", chipLabel: "Besok, 7 Des", fullLabel: "Senin, 7 Des" }
    ],
    sessions: [
      { id: "pagi", name: "Sesi Pagi", hours: "08.00-11.30" },
      { id: "siang", name: "Sesi Siang", hours: "13.00-15.00" }
    ],
    clinicsByDate: {
      today: [
        { id: "umum", name: "Poli Umum", doctor: "dr. Ratna Dewi", quota: 8, tone: "normal", prefix: "A", serving: "A-012", nextNum: "A-019", eta: "±25 Menit" },
        { id: "gigi", name: "Poli Gigi", doctor: "drg. Hendra Wijaya", quota: 3, tone: "warning", prefix: "B", serving: "B-005", nextNum: "B-009", eta: "±20 Menit" },
        { id: "kia", name: "Poli KIA (Ibu & Anak)", doctor: "Bidan Lestari, S.Tr.Keb", quota: 6, tone: "normal", prefix: "C", serving: "C-004", nextNum: "C-008", eta: "±18 Menit" },
        { id: "lansia", name: "Poli Lansia", doctor: "dr. Agus Pratama", quota: 0, tone: "full", prefix: "D", serving: "D-015", nextNum: "D-021", eta: "-" }
      ],
      tomorrow: [
        { id: "umum", name: "Poli Umum", doctor: "dr. Ratna Dewi", quota: 14, tone: "normal", prefix: "A", serving: "-", nextNum: "A-004", eta: "±15 Menit" },
        { id: "gigi", name: "Poli Gigi", doctor: "drg. Hendra Wijaya", quota: 9, tone: "normal", prefix: "B", serving: "-", nextNum: "B-003", eta: "±15 Menit" },
        { id: "kia", name: "Poli KIA (Ibu & Anak)", doctor: "Bidan Lestari, S.Tr.Keb", quota: 11, tone: "normal", prefix: "C", serving: "-", nextNum: "C-002", eta: "±10 Menit" },
        { id: "lansia", name: "Poli Lansia", doctor: "dr. Agus Pratama", quota: 10, tone: "normal", prefix: "D", serving: "-", nextNum: "D-001", eta: "±10 Menit" }
      ]
    },
    booking: {
      patientId: "p1",
      dateId: "today",
      sessionId: "pagi",
      clinicId: "umum",
      complaint: ""
    },
    activeTicket: {
      number: "A-019",
      clinicName: "Poli Umum",
      patientName: "Budi Santoso",
      dateFull: "Minggu, 6 Des",
      sessionLabel: "Sesi Pagi (08.00-11.30)",
      serving: "A-012",
      eta: "±25 Menit",
      etaShort: "25 menit",
      checkedIn: false
    },
    visitHistory: [
      { id: "v1", date: "18 Nov 2026", clinic: "Poli Umum", patient: "Budi Santoso", status: "Selesai" },
      { id: "v2", date: "04 Okt 2026", clinic: "Poli Gigi", patient: "Budi Santoso", status: "Selesai" }
    ]
  };

  const deviceEl = document.getElementById("androidDevice");
  const bottomNavEl = document.getElementById("bottomNav");
  const snackbarEl = document.getElementById("snackbar");
  const modalBackdropEl = document.getElementById("modalBackdrop");
  const modalTitleEl = document.getElementById("modalTitle");
  const modalBodyEl = document.getElementById("modalBody");
  const modalActionsEl = document.getElementById("modalActions");
  let snackTimer = null;

  function showSnackbar(message) {
    snackbarEl.textContent = message;
    snackbarEl.classList.remove("hidden");
    clearTimeout(snackTimer);
    snackTimer = setTimeout(() => {
      snackbarEl.classList.add("hidden");
    }, 3000);
  }

  function openModal({ title, bodyHtml, actions }) {
    modalTitleEl.textContent = title;
    modalBodyEl.innerHTML = bodyHtml;
    modalActionsEl.innerHTML = "";
    actions.forEach((act) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `m3-btn ${act.className || "m3-btn-outlined"}`;
      btn.textContent = act.label;
      btn.addEventListener("click", () => {
        if (act.onClick) act.onClick();
        if (act.close !== false) closeModal();
      });
      modalActionsEl.appendChild(btn);
    });
    modalBackdropEl.classList.remove("hidden");
  }

  function closeModal() {
    modalBackdropEl.classList.add("hidden");
  }

  function navigateTo(screenId) {
    state.currentScreen = screenId;
    document.querySelectorAll(".screen").forEach((el) => {
      el.classList.toggle("active", el.id === `screen-${screenId}`);
    });

    const showBottomNav = ["home", "ticket", "profile"].includes(screenId);
    bottomNavEl.classList.toggle("hidden", !showBottomNav);

    document.querySelectorAll(".bnav-item").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.nav === screenId);
    });

    document.querySelectorAll("[data-page-jump]").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.pageJump === screenId);
    });

    if (screenId === "home") renderHomeQueueSlot();
    if (screenId === "select") renderSelectScreen();
    if (screenId === "confirm") renderConfirmScreen();
    if (screenId === "ticket") renderTicketScreen();
    if (screenId === "profile") renderProfileScreen();
  }

  function getSelectedPatient() {
    return state.patients.find((p) => p.id === state.booking.patientId) || state.patients[0];
  }

  function getSelectedDate() {
    return state.dates.find((d) => d.id === state.booking.dateId) || state.dates[0];
  }

  function getSelectedSession() {
    return state.sessions.find((s) => s.id === state.booking.sessionId) || state.sessions[0];
  }

  function getClinicsForCurrentDate() {
    return state.clinicsByDate[state.booking.dateId] || state.clinicsByDate.today;
  }

  function getSelectedClinic() {
    const list = getClinicsForCurrentDate();
    return list.find((c) => c.id === state.booking.clinicId && c.quota > 0) || list.find((c) => c.quota > 0);
  }

  /* ---------- RENDER: HOME ACTIVE QUEUE ---------- */
  function renderHomeQueueSlot() {
    const slot = document.getElementById("homeActiveQueueSlot");
    if (!state.activeTicket) {
      slot.innerHTML = `
        <div class="empty-queue-box">
          Belum ada antrean aktif hari ini. Ketuk <strong>Ambil Antrean Online</strong> di atas untuk mendaftar.
        </div>
      `;
      return;
    }
    const t = state.activeTicket;
    slot.innerHTML = `
      <button class="active-queue-card" id="homeTicketShortcut" type="button">
        <div class="aq-top">
          <span>ANTREAN AKTIF</span>
          <span>${t.checkedIn ? "Sudah Check-in" : "Belum Check-in"}</span>
        </div>
        <div class="aq-main tabular">
          Antrean Hari Ini: ${t.number} • ${t.clinicName} • Estimasi ${t.etaShort}
        </div>
        <span class="aq-link">Lihat Tiket &amp; QR Check-in</span>
      </button>
    `;
    document.getElementById("homeTicketShortcut").addEventListener("click", () => navigateTo("ticket"));
  }

  /* ---------- RENDER: SELECT CLINIC & SCHEDULE ---------- */
  function renderSelectScreen() {
    // 1. Patients
    const patientList = document.getElementById("patientList");
    patientList.innerHTML = state.patients.map((p) => {
      const sel = p.id === state.booking.patientId;
      return `
        <button type="button" class="patient-card-chip ${sel ? "selected" : ""}" data-patient="${p.id}" role="radio" aria-checked="${sel}">
          <span class="patient-chip-name">${p.name}</span>
          <span class="patient-chip-role">(${p.relation})</span>
        </button>
      `;
    }).join("");

    patientList.querySelectorAll("[data-patient]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.booking.patientId = btn.dataset.patient;
        renderSelectScreen();
      });
    });

    // 2. Dates
    const dateRow = document.getElementById("dateChipRow");
    dateRow.innerHTML = state.dates.map((d) => {
      const sel = d.id === state.booking.dateId;
      return `
        <button type="button" class="select-chip ${sel ? "selected" : ""}" data-date="${d.id}" role="radio" aria-checked="${sel}">
          <span>${d.chipLabel}</span>
        </button>
      `;
    }).join("");

    dateRow.querySelectorAll("[data-date]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.booking.dateId = btn.dataset.date;
        const clinics = getClinicsForCurrentDate();
        const cur = clinics.find((c) => c.id === state.booking.clinicId);
        if (!cur || cur.quota === 0) {
          const firstAvail = clinics.find((c) => c.quota > 0);
          state.booking.clinicId = firstAvail ? firstAvail.id : "";
        }
        renderSelectScreen();
      });
    });

    // 2b. Sessions
    const sessionRow = document.getElementById("sessionChipRow");
    sessionRow.innerHTML = state.sessions.map((s) => {
      const sel = s.id === state.booking.sessionId;
      return `
        <button type="button" class="select-chip ${sel ? "selected" : ""}" data-session="${s.id}" role="radio" aria-checked="${sel}">
          <span>${s.name}</span>
          <span class="chip-sub tabular">${s.hours}</span>
        </button>
      `;
    }).join("");

    sessionRow.querySelectorAll("[data-session]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.booking.sessionId = btn.dataset.session;
        renderSelectScreen();
      });
    });

    // 3. Clinics
    const clinics = getClinicsForCurrentDate();
    const clinicList = document.getElementById("clinicList");
    clinicList.innerHTML = clinics.map((c) => {
      const disabled = c.quota === 0;
      const sel = !disabled && c.id === state.booking.clinicId;
      let badgeHtml = "";
      if (disabled) {
        badgeHtml = `<span class="status-pill pill-error">Kuota Penuh</span>`;
      } else if (c.tone === "warning") {
        badgeHtml = `<span class="status-pill pill-warning tabular">Tersisa ${c.quota} kuota</span>`;
      } else {
        badgeHtml = `<span class="status-pill pill-mint tabular">Tersisa ${c.quota} kuota</span>`;
      }

      const tomorrowLink = disabled
        ? `<button type="button" class="check-tomorrow-btn" data-check-tomorrow="true">Cek Jadwal Besok</button>`
        : "";

      return `
        <div class="clinic-card ${sel ? "selected" : ""} ${disabled ? "disabled" : ""}" data-clinic="${c.id}" role="radio" aria-checked="${sel}" aria-disabled="${disabled}" tabindex="${disabled ? -1 : 0}">
          <div class="clinic-card-left">
            <span class="clinic-name">${c.name}</span>
            <span class="clinic-doctor">${c.doctor}</span>
          </div>
          <div class="clinic-card-right">
            ${badgeHtml}
            ${tomorrowLink}
          </div>
        </div>
      `;
    }).join("");

    clinicList.querySelectorAll(".clinic-card:not(.disabled)").forEach((card) => {
      const selectClinic = () => {
        state.booking.clinicId = card.dataset.clinic;
        renderSelectScreen();
      };
      card.addEventListener("click", selectClinic);
      card.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          selectClinic();
        }
      });
    });

    clinicList.querySelectorAll("[data-check-tomorrow]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        state.booking.dateId = "tomorrow";
        state.booking.clinicId = "lansia";
        renderSelectScreen();
        showSnackbar("Menampilkan jadwal Besok, 7 Des — Poli Lansia tersedia.");
      });
    });
  }

  /* ---------- RENDER: CONFIRMATION ---------- */
  function renderConfirmScreen() {
    const patient = getSelectedPatient();
    const date = getSelectedDate();
    const session = getSelectedSession();
    const clinic = getSelectedClinic();

    const card = document.getElementById("confirmSummaryCard");
    card.innerHTML = `
      <div class="summary-row">
        <span class="summary-label">Nama Pasien</span>
        <span class="summary-value">${patient.name}</span>
      </div>
      <div class="summary-row">
        <span class="summary-label">Nomor BPJS</span>
        <span class="summary-value tabular">${patient.bpjs}</span>
      </div>
      <div class="summary-row">
        <span class="summary-label">Faskes</span>
        <span class="summary-value">${FASKES_NAME}</span>
      </div>
      <div class="summary-row">
        <span class="summary-label">Poli Tujuan</span>
        <span class="summary-value">${clinic.name}</span>
      </div>
      <div class="summary-row">
        <span class="summary-label">Tanggal &amp; Sesi</span>
        <span class="summary-value">${date.fullLabel} • ${session.name}</span>
      </div>
    `;
    document.getElementById("complaintInput").value = state.booking.complaint;
  }

  /* ---------- RENDER: LIVE QUEUE TICKET ---------- */
  function buildQrSvg() {
    // Deterministic crisp QR pattern (21x21 modules)
    const size = 21;
    const mod = 6;
    const pad = 6;
    const dim = size * mod + pad * 2;
    const grid = Array.from({ length: size }, () => Array(size).fill(0));

    function drawFinder(ox, oy) {
      for (let r = 0; r < 7; r++) {
        for (let c = 0; c < 7; c++) {
          const border = r === 0 || r === 6 || c === 0 || c === 6;
          const center = r >= 2 && r <= 4 && c >= 2 && c <= 4;
          grid[oy + r][ox + c] = border || center ? 1 : 0;
        }
      }
    }
    drawFinder(0, 0);
    drawFinder(14, 0);
    drawFinder(0, 14);

    // Deterministic data modules
    const pattern = [
      "0101101", "1010011", "0111010", "1100101", "0011110",
      "1010101", "0110011", "1101001", "0101110", "1001011",
      "1110100", "0011011", "1011101"
    ];
    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size; c++) {
        const inTopLeft = r < 8 && c < 8;
        const inTopRight = r < 8 && c >= 13;
        const inBotLeft = r >= 13 && c < 8;
        if (inTopLeft || inTopRight || inBotLeft) continue;
        const rowStr = pattern[(r * 3 + c) % pattern.length];
        grid[r][c] = rowStr[(r + c) % rowStr.length] === "1" ? 1 : 0;
      }
    }

    let rects = `<rect width="${dim}" height="${dim}" fill="#FFFFFF"/>`;
    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size; c++) {
        if (grid[r][c]) {
          rects += `<rect x="${pad + c * mod}" y="${pad + r * mod}" width="${mod}" height="${mod}" fill="#0F172A"/>`;
        }
      }
    }
    return `<svg width="138" height="138" viewBox="0 0 ${dim} ${dim}" role="img" aria-label="QR Code Check-in Antrean">${rects}</svg>`;
  }

  function renderTicketScreen() {
    const body = document.getElementById("ticketScreenBody");
    if (!state.activeTicket) {
      body.innerHTML = `
        <div class="card empty-ticket-state">
          <div class="empty-ticket-icon" aria-hidden="true">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor"><path d="M22 10V6c0-1.11-.9-2-2-2H4c-1.1 0-1.99.89-1.99 2v4c1.1 0 1.99.9 1.99 2s-.89 2-2 2v4c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2v-4c-1.1 0-2-.9-2-2s.9-2 2-2z"/></svg>
          </div>
          <h2 class="section-title" style="margin-bottom:0;">Tidak Ada Antrean Aktif</h2>
          <p class="qr-helper">Anda belum mengambil nomor antrean untuk hari ini atau besok.</p>
          <button class="m3-btn m3-btn-primary m3-btn-full" id="emptyTakeQueueBtn" type="button">Ambil Antrean Online</button>
        </div>
      `;
      document.getElementById("emptyTakeQueueBtn").addEventListener("click", () => navigateTo("select"));
      return;
    }

    const t = state.activeTicket;
    body.innerHTML = `
      <article class="boarding-pass">
        <div class="bp-upper">
          <div class="bp-kicker">Nomor Antrean Anda</div>
          <div class="bp-number tabular">${t.number}</div>
          <div class="bp-clinic-patient">${t.clinicName} • ${t.patientName}</div>
          <div class="bp-session">${FASKES_NAME} • ${t.dateFull}</div>

          <div class="bp-metrics">
            <div class="bp-metric-box">
              <div class="bp-metric-label">Sedang Dilayani</div>
              <div class="bp-metric-val tabular">${t.serving}</div>
            </div>
            <div class="bp-metric-box">
              <div class="bp-metric-label">Estimasi Tunggu</div>
              <div class="bp-metric-val tabular">${t.eta}</div>
            </div>
          </div>
        </div>

        <div class="bp-perforation" aria-hidden="true">
          <div class="bp-dashed-line"></div>
        </div>

        <div class="bp-lower">
          <span class="status-pill ${t.checkedIn ? "pill-success" : "pill-warning"}">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
              <path d="${t.checkedIn ? "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z" : "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"}"/>
            </svg>
            ${t.checkedIn ? "Sudah Check-in di Lokasi" : "Belum Check-in di Lokasi"}
          </span>

          <div class="qr-frame">${buildQrSvg()}</div>

          <p class="qr-helper">
            Tunjukkan QR ini ke mesin anjungan atau loket Puskesmas untuk check-in
          </p>
        </div>
      </article>

      <button class="m3-btn m3-btn-danger-outlined m3-btn-full" id="cancelQueueBtn" type="button">
        Batalkan Antrean
      </button>
    `;

    document.getElementById("cancelQueueBtn").addEventListener("click", () => {
      openModal({
        title: "Batalkan Antrean?",
        bodyHtml: `Nomor antrean <strong>${t.number} (${t.clinicName})</strong> atas nama <strong>${t.patientName}</strong> akan dibatalkan dan kuota dikembalikan ke Puskesmas.`,
        actions: [
          { label: "Kembali", className: "m3-btn-outlined" },
          {
            label: "Ya, Batalkan",
            className: "m3-btn-danger-filled",
            onClick: () => {
              state.activeTicket = null;
              renderTicketScreen();
              renderHomeQueueSlot();
              showSnackbar("Antrean berhasil dibatalkan.");
            }
          }
        ]
      });
    });
  }

  /* ---------- RENDER: PROFILE & HISTORY ---------- */
  function renderProfileScreen() {
    const familyList = document.getElementById("familyMemberList");
    familyList.innerHTML = state.patients.map((p) => `
      <div class="list-item">
        <div class="list-item-main">
          <span class="list-item-title">${p.name}</span>
          <span class="list-item-sub">${p.roleLabel} • <span class="tabular">${p.bpjs}</span></span>
        </div>
        <span class="status-pill pill-mint">Aktif</span>
      </div>
    `).join("");

    const historyList = document.getElementById("visitHistoryList");
    historyList.innerHTML = state.visitHistory.map((v) => `
      <div class="list-item">
        <div class="list-item-main">
          <span class="list-item-title">${v.clinic}</span>
          <span class="list-item-sub">${v.date} • ${v.patient}</span>
        </div>
        <span class="status-pill pill-success">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/></svg>
          ${v.status}
        </span>
      </div>
    `).join("");
  }

  /* ---------- EVENT WIRING ---------- */
  // Login Form
  const passwordInput = document.getElementById("passwordInput");
  const togglePasswordBtn = document.getElementById("togglePasswordBtn");
  togglePasswordBtn.addEventListener("click", () => {
    const isPass = passwordInput.type === "password";
    passwordInput.type = isPass ? "text" : "password";
    togglePasswordBtn.setAttribute("aria-pressed", String(isPass));
    togglePasswordBtn.setAttribute("aria-label", isPass ? "Sembunyikan kata sandi" : "Tampilkan kata sandi");
  });

  document.getElementById("forgotPasswordBtn").addEventListener("click", () => {
    openModal({
      title: "Reset Kata Sandi JKN",
      bodyHtml: "Tautan atur ulang kata sandi akan dikirim ke email akun BPJS Kesehatan Anda yang terdaftar (<strong>budi.santoso@email.id</strong>).",
      actions: [
        { label: "Batal", className: "m3-btn-outlined" },
        {
          label: "Kirim Tautan",
          className: "m3-btn-primary",
          onClick: () => showSnackbar("Tautan reset kata sandi telah dikirim ke email Anda.")
        }
      ]
    });
  });

  document.getElementById("loginForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const email = document.getElementById("emailInput").value.trim();
    const pass = passwordInput.value.trim();
    const errEl = document.getElementById("loginError");
    if (!email || !email.includes("@")) {
      errEl.textContent = "Masukkan alamat email BPJS Kesehatan yang valid.";
      return;
    }
    if (pass.length < 4) {
      errEl.textContent = "Kata sandi minimal 4 karakter.";
      return;
    }
    errEl.textContent = "";
    navigateTo("home");
    showSnackbar("Berhasil masuk. Faskes 1 disinkronkan.");
  });

  // Home CTA
  document.getElementById("homeStartQueueBtn").addEventListener("click", () => navigateTo("select"));

  // Select Clinic -> Confirm
  document.getElementById("selectBackBtn").addEventListener("click", () => navigateTo("home"));
  document.getElementById("selectNextBtn").addEventListener("click", () => {
    const clinic = getSelectedClinic();
    if (!clinic) {
      showSnackbar("Pilih poli tujuan yang masih memiliki kuota.");
      return;
    }
    navigateTo("confirm");
  });

  // Confirm -> Live Ticket
  document.getElementById("confirmBackBtn").addEventListener("click", () => {
    state.booking.complaint = document.getElementById("complaintInput").value;
    navigateTo("select");
  });

  document.getElementById("confirmSubmitBtn").addEventListener("click", () => {
    const patient = getSelectedPatient();
    const date = getSelectedDate();
    const session = getSelectedSession();
    const clinic = getSelectedClinic();
    state.booking.complaint = document.getElementById("complaintInput").value;

    state.activeTicket = {
      number: clinic.nextNum,
      clinicName: clinic.name,
      patientName: patient.name,
      dateFull: date.fullLabel,
      sessionLabel: `${session.name} (${session.hours})`,
      serving: clinic.serving,
      eta: clinic.eta,
      etaShort: clinic.eta.replace("±", "").toLowerCase(),
      checkedIn: false
    };

    navigateTo("ticket");
    showSnackbar(`Nomor antrean ${clinic.nextNum} berhasil diambil & tersimpan offline.`);
  });

  // Profile actions
  document.getElementById("addFamilyBtn").addEventListener("click", () => {
    openModal({
      title: "Tambah Anggota Keluarga (1 KK)",
      bodyHtml: `
        <div class="m3-field" style="margin-bottom:10px;">
          <label class="m3-label" for="newFamName">Nama Lengkap</label>
          <input class="m3-input" id="newFamName" type="text" placeholder="Contoh: Rina Santoso" />
        </div>
        <div class="m3-field" style="margin-bottom:0;">
          <label class="m3-label" for="newFamRel">Hubungan Keluarga</label>
          <input class="m3-input" id="newFamRel" type="text" placeholder="Contoh: Istri - 1 KK" />
        </div>
      `,
      actions: [
        { label: "Batal", className: "m3-btn-outlined" },
        {
          label: "Simpan",
          className: "m3-btn-primary",
          onClick: () => {
            const nameInput = document.getElementById("newFamName").value.trim();
            const relInput = document.getElementById("newFamRel").value.trim() || "Keluarga - 1 KK";
            if (!nameInput) {
              showSnackbar("Nama anggota keluarga wajib diisi.");
              return;
            }
            state.patients.push({
              id: `p${Date.now()}`,
              name: nameInput,
              relation: relInput,
              bpjs: `0001 8492 0384${state.patients.length + 1}`,
              roleLabel: relInput
            });
            renderProfileScreen();
            showSnackbar(`${nameInput} ditambahkan ke daftar 1 KK.`);
          }
        }
      ]
    });
  });

  document.getElementById("logoutBtn").addEventListener("click", () => {
    navigateTo("login");
    showSnackbar("Anda telah keluar dari akun.");
  });

  // Bottom Navigation & Avatar shortcut
  document.querySelectorAll("[data-nav]").forEach((btn) => {
    btn.addEventListener("click", () => navigateTo(btn.dataset.nav));
  });

  // Studio Bar Controls
  document.querySelectorAll("[data-page-jump]").forEach((btn) => {
    btn.addEventListener("click", () => navigateTo(btn.dataset.pageJump));
  });

  document.getElementById("themeToggleBtn").addEventListener("click", (e) => {
    const isDark = deviceEl.dataset.theme === "dark";
    deviceEl.dataset.theme = isDark ? "light" : "dark";
    e.currentTarget.textContent = isDark ? "Tema: Terang" : "Tema: Gelap";
  });

  document.getElementById("fontScaleToggleBtn").addEventListener("click", (e) => {
    const isLarge = deviceEl.dataset.scale === "large";
    deviceEl.dataset.scale = isLarge ? "normal" : "large";
    e.currentTarget.textContent = isLarge ? "Teks: Normal" : "Teks: Besar (Lansia)";
  });

  modalBackdropEl.addEventListener("click", (e) => {
    if (e.target === modalBackdropEl) closeModal();
  });

  // Initial render
  navigateTo("login");
})();
