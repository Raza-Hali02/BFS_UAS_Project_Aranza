import random
import streamlit as st
import streamlit.components.v1 as components
from bfs_grid import MODES, bfs_shortest_path, generate_grid, validate_points

st.set_page_config(
    page_title="Simulasi BFS Grid Pathfinder",
    page_icon="🧭",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #ffffff;
        color: #0f172a;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1180px;
    }

    /* Readable dark text on light background */
    .stApp p, .stApp label, .stApp span, .stApp div,
    [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *,
    .stMarkdown p, .stMarkdown li {
        color: #0f172a;
    }

    /* Hero banner */
    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
        color: #ffffff !important;
        border-radius: 14px;
        padding: 1.5rem 1.75rem;
        margin-bottom: 1.25rem;
    }
    .hero-title {
        font-size: 1.75rem;
        font-weight: 800;
        color: #ffffff !important;
        margin: 0 0 0.35rem 0;
    }
    .hero-sub {
        font-size: 0.95rem;
        color: #dbeafe !important;
        margin: 0;
    }

    /* Light-themed inputs, selectboxes, number inputs, and text areas */
    [data-baseweb="input"] > div,
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div,
    textarea {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
    }
    [data-baseweb="input"] input,
    [data-baseweb="base-input"] input,
    [data-baseweb="select"] span,
    [data-baseweb="select"] div,
    textarea {
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
    }

    /* Dropdown selectbox: pick-only, light popover list */
    [data-baseweb="select"] {
        cursor: pointer !important;
    }
    [data-baseweb="select"] input {
        caret-color: transparent !important;
        opacity: 0 !important;
        width: 1px !important;
        padding: 0 !important;
        pointer-events: none !important;
    }
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="popover"] ul,
    [data-baseweb="popover"] li,
    [role="listbox"],
    [role="listbox"] li,
    [role="option"] {
        background-color: #ffffff !important;
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
    }
    [role="option"]:hover,
    [data-baseweb="popover"] li:hover {
        background-color: #eff6ff !important;
        color: #1e3a8a !important;
        -webkit-text-fill-color: #1e3a8a !important;
    }

    [data-testid="stNumberInput"] button {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
    }

    /* Slider styling */
    [data-testid="stSlider"] [role="slider"] {
        background-color: #1d4ed8 !important;
        border-color: #1d4ed8 !important;
    }
    [data-testid="stSlider"] [data-testid="stSliderTrackActive"] {
        background-color: #1d4ed8 !important;
    }
    [data-testid="stSlider"] [data-testid="stThumbValue"] {
        color: #1d4ed8 !important;
        font-weight: 700;
    }

    /* Alerts / info / success / warning banners */
    [data-testid="stAlert"],
    [data-testid="stAlert"] > div,
    [data-testid="stAlert"] * {
        background-color: #eff6ff !important;
        color: #0f172a !important;
        border-color: #93c5fd !important;
    }

    /* Expander */
    [data-testid="stExpander"],
    [data-testid="stExpander"] details,
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] details > div {
        background-color: #f8fafc !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
    }

    /* Metrics */
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] *,
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: #0f172a !important;
    }

    /* Primary action buttons (single outer pill, no nested rings) */
    [data-testid="stBaseButton-primary"] {
        background-color: #1d4ed8 !important;
        border: 1px solid #1d4ed8 !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        border-radius: 999px !important;
        font-weight: 600 !important;
    }
    [data-testid="stBaseButton-primary"] * {
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    [data-testid="stBaseButton-primary"]:hover {
        background-color: #1e40af !important;
        border-color: #1e40af !important;
    }

    /* Secondary action buttons (single outer pill, no nested rings) */
    [data-testid="stBaseButton-secondary"] {
        background-color: #f8fafc !important;
        border: 1px solid #94a3b8 !important;
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
        border-radius: 999px !important;
        font-weight: 600 !important;
    }
    [data-testid="stBaseButton-secondary"] * {
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
    }
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #eff6ff !important;
        border-color: #1d4ed8 !important;
        color: #1d4ed8 !important;
    }
    [data-testid="stBaseButton-secondary"]:hover * {
        color: #1d4ed8 !important;
        -webkit-text-fill-color: #1d4ed8 !important;
    }

    /* Status badge strip for Start & Goal */
    .point-strip {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-bottom: 0.6rem;
    }
    .badge-start {
        background-color: #16a34a;
        color: #ffffff !important;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
    }
    .badge-goal {
        background-color: #dc2626;
        color: #ffffff !important;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
    }

    /* Legend & Consistent Grid Table */
    .legend-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-bottom: 0.75rem;
        font-size: 0.85rem;
    }
    .legend-item {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.2rem 0.55rem;
        border: 1px solid #cbd5e1;
        border-radius: 999px;
        background: #f8fafc;
        color: #0f172a !important;
    }
    .swatch {
        width: 12px;
        height: 12px;
        border-radius: 3px;
        display: inline-block;
        border: 1px solid rgba(15, 23, 42, 0.25);
    }
    .grid-table {
        border-collapse: collapse;
        margin: 0 auto;
        user-select: none;
    }
    .grid-table td {
        width: 34px;
        height: 34px;
        text-align: center;
        vertical-align: middle;
        border: 1px solid #cbd5e1;
        font-size: 0.8rem;
        font-weight: 700;
        padding: 0;
    }
    .grid-table td.pickable-cell {
        cursor: pointer;
    }
    .grid-table td.pickable-cell:hover {
        outline: 2px solid #1d4ed8;
        outline-offset: -2px;
    }
    .cell-free { background-color: #ffffff; color: #64748b !important; }
    .cell-wall { background-color: #1e293b; color: #f8fafc !important; }
    .cell-visited { background-color: #bfdbfe; color: #1e3a8a !important; }
    .cell-path { background-color: #2563eb; color: #ffffff !important; }
    .cell-start { background-color: #16a34a; color: #ffffff !important; }
    .cell-goal { background-color: #dc2626; color: #ffffff !important; }

    /* Completely hide sync button */
    .sync-btn-marker {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(
    """
    <script>
    (function() {
        let doc = null;
        let win = null;
        try {
            win = window.parent;
            doc = win.document;
        } catch (e) {
            win = window;
            doc = document;
        }

        function hideSyncButton() {
            const markers = doc.querySelectorAll('.sync-btn-marker');
            markers.forEach((m) => {
                const c = m.closest('[data-testid="stElementContainer"]');
                if (c) {
                    c.style.setProperty('display', 'none', 'important');
                    const next = c.nextElementSibling;
                    if (next && next.matches('[data-testid="stElementContainer"]')) {
                        next.style.setProperty('display', 'none', 'important');
                    }
                }
            });
        }

        function bindGridCells() {
            const cells = doc.querySelectorAll('.grid-table td.pickable-cell');
            cells.forEach((td) => {
                if (td.dataset.boundClick) return;
                td.dataset.boundClick = "1";
                td.addEventListener("click", (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    const r = td.getAttribute("data-r");
                    const c = td.getAttribute("data-c");
                    const seq = String(Date.now()) + "_" + String(Math.floor(Math.random() * 100000));
                    try {
                        const url = new URL(win.location.href);
                        url.searchParams.set("pick", `${r},${c}`);
                        url.searchParams.set("seq", seq);
                        win.history.replaceState({}, "", url.toString());
                    } catch (_) {}

                    const syncBtn = Array.from(doc.querySelectorAll('button')).find(
                        (b) => (b.innerText || '').trim() === 'SYNC_PICK'
                    );
                    if (syncBtn) {
                        syncBtn.click();
                    }
                });
            });
        }

        function lockSelectInputs() {
            const inputs = doc.querySelectorAll('[data-baseweb="select"] input');
            inputs.forEach((inp) => {
                if (!inp.dataset.locked) {
                    inp.dataset.locked = "1";
                    inp.readOnly = true;
                    inp.addEventListener("beforeinput", (e) => e.preventDefault());
                    inp.addEventListener("keydown", (e) => {
                        if (!["ArrowDown", "ArrowUp", "Escape", "Tab", "Enter"].includes(e.key)) {
                            e.preventDefault();
                        }
                    });
                }
            });
        }

        function runAll() {
            hideSyncButton();
            bindGridCells();
            lockSelectInputs();
        }

        runAll();
        const timer = setInterval(runAll, 150);
        setTimeout(() => clearInterval(timer), 6000);
        if (doc && doc.body) {
            const observer = new MutationObserver(runAll);
            observer.observe(doc.body, { childList: true, subtree: true });
        }
    })();
    </script>
    """,
    height=0,
)


def format_coords_text(coords: list[tuple[int, int]]) -> str:
    return "\n".join(f"{r},{c}" for r, c in coords)


def build_scenario_key(
    rows: int,
    cols: int,
    mode: str,
    seed_val: int,
    density: float,
    obstacle_count: int,
    is_manual_points: bool,
) -> tuple:
    active_obs = (
        tuple(
            pt
            for pt in st.session_state.saved_obstacles
            if pt != st.session_state.manual_start and pt != st.session_state.manual_goal
        )
        if mode == "Semua Manual"
        else None
    )
    return (
        rows,
        cols,
        mode,
        seed_val,
        round(float(density), 4),
        obstacle_count,
        st.session_state.manual_start if is_manual_points else None,
        st.session_state.manual_goal if is_manual_points else None,
        active_obs,
    )


def clamp_point(pt: tuple[int, int], rows: int, cols: int) -> tuple[int, int]:
    return (max(0, min(rows - 1, pt[0])), max(0, min(cols - 1, pt[1])))


def render_grid_html(
    grid: list[list[int]],
    start: tuple[int, int],
    goal: tuple[int, int],
    visited_order: list[tuple[int, int]],
    path: list[tuple[int, int]],
    interactive: bool = False,
    pick_target: str | None = None,
    draft_obstacles: set[tuple[int, int]] | None = None,
) -> str:
    visited_set = set(visited_order)
    path_set = set(path)
    rows_html = []

    for r, row in enumerate(grid):
        cells_html = []
        for c, val in enumerate(row):
            pos = (r, c)
            is_wall = (
                (pos in draft_obstacles)
                if (interactive and pick_target == "obstacle" and draft_obstacles is not None)
                else (val == 1)
            )
            if pos == start:
                cls, label = "cell-start", "S"
            elif pos == goal:
                cls, label = "cell-goal", "G"
            elif pos in path_set:
                cls, label = "cell-path", "•"
            elif is_wall:
                cls, label = "cell-wall", "#"
            elif pos in visited_set:
                cls, label = "cell-visited", "·"
            else:
                cls, label = "cell-free", ""

            extra_cls = " pickable-cell" if interactive else ""
            attrs = f' data-r="{r}" data-c="{c}"' if interactive else ""
            cells_html.append(f'<td class="{cls}{extra_cls}"{attrs}>{label}</td>')
        rows_html.append(f"<tr>{''.join(cells_html)}</tr>")

    return (
        f'<div style="overflow-x:auto;">'
        f'<table class="grid-table">{"".join(rows_html)}</table>'
        f"</div>"
    )


def render_legend() -> None:
    st.markdown(
        """
        <div class="legend-row">
            <span class="legend-item"><span class="swatch" style="background:#16a34a;"></span>Start (S)</span>
            <span class="legend-item"><span class="swatch" style="background:#dc2626;"></span>Goal (G)</span>
            <span class="legend-item"><span class="swatch" style="background:#2563eb;"></span>Rute Terpendek</span>
            <span class="legend-item"><span class="swatch" style="background:#bfdbfe;"></span>Dikunjungi (FIFO)</span>
            <span class="legend-item"><span class="swatch" style="background:#1e293b;"></span>Rintangan</span>
            <span class="legend-item"><span class="swatch" style="background:#ffffff;"></span>Sel Bebas</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Session state initialization
if "bfs_solved" not in st.session_state:
    st.session_state.bfs_solved = False
if "scenario_key" not in st.session_state:
    st.session_state.scenario_key = None
if "seed_num" not in st.session_state:
    st.session_state.seed_num = 42
if "pick_target" not in st.session_state:
    st.session_state.pick_target = None  # None | "start" | "goal" | "obstacle"
if "manual_start" not in st.session_state:
    st.session_state.manual_start = (0, 0)
if "manual_goal" not in st.session_state:
    st.session_state.manual_goal = (11, 11)
if "draft_start" not in st.session_state:
    st.session_state.draft_start = st.session_state.manual_start
if "draft_goal" not in st.session_state:
    st.session_state.draft_goal = st.session_state.manual_goal
if "saved_obstacles" not in st.session_state:
    st.session_state.saved_obstacles = [(1, 2), (2, 2), (3, 2), (4, 2)]
if "draft_obstacles" not in st.session_state:
    st.session_state.draft_obstacles = set(st.session_state.saved_obstacles)
if "pick_feedback" not in st.session_state:
    st.session_state.pick_feedback = None
if "last_seq" not in st.session_state:
    st.session_state.last_seq = ""

st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-title">Simulasi Pencarian Rute Terpendek Berbasis Grid (BFS)</div>
        <p class="hero-sub">
            Pencarian tak terinformasi (uninformed search) dengan antrean FIFO dan biaya langkah seragam (1) pada grid minimal 10×10.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Petunjuk Singkat Penggunaan", expanded=False):
    st.markdown(
        """
        1. Atur **Baris** dan **Kolom** grid (minimal `10 × 10`).
        2. Pilih **Mode Konten Grid** dari dropdown. Pada mode manual, tekan **Set Start**, **Set Goal**, atau **Set Rintangan**, klik sel pada grid untuk memilih titik/rintangan, lalu tekan tombol **Simpan**.
        3. Klik **Jalankan BFS** untuk melihat rute terpendek, urutan eksplorasi, dan metrik kinerja.
        4. **Perilaku Rintangan:** Posisi rintangan acak tetap stabil selama **Seed Acak** tidak diubah; perubahan titik **Start/Goal** hanya menimpa sel titik tersebut tanpa mengacak ulang rintangan lain, dan penambahan jumlah/kepadatan rintangan hanya menambahkan rintangan baru pada posisi acak berikutnya.
        """
    )

left_ctrl, right_view = st.columns([1.0, 1.5], gap="large")

with left_ctrl:
    st.subheader("Pengaturan Skenario")

    c_rows, c_cols = st.columns(2)
    with c_rows:
        rows = int(
            st.number_input(
                "Jumlah Baris (≥ 10)", min_value=10, max_value=25, value=12, step=1, key="grid_rows"
            )
        )
    with c_cols:
        cols = int(
            st.number_input(
                "Jumlah Kolom (≥ 10)", min_value=10, max_value=25, value=12, step=1, key="grid_cols"
            )
        )

    mode = st.selectbox("Mode Konten Grid", options=MODES, key="grid_mode")

    is_manual_points = mode in (
        "Rintangan Acak, Titik Manual",
        "Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)",
        "Semua Manual",
    )

    density = 0.20
    obstacle_count = 15

    if mode != "Semua Manual":
        c_seed, c_rand = st.columns([1.5, 1])
        with c_seed:
            seed_val = int(
                st.number_input(
                    "Seed Acak",
                    min_value=0,
                    max_value=999999,
                    value=st.session_state.seed_num,
                    step=1,
                )
            )
            st.session_state.seed_num = seed_val
        with c_rand:
            st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
            if st.button("Acak Seed", type="secondary", use_container_width=True):
                st.session_state.seed_num = random.randint(1, 999999)
                st.session_state.bfs_solved = False
                st.rerun()
    else:
        seed_val = st.session_state.seed_num

    if is_manual_points:
        st.session_state.manual_start = clamp_point(
            st.session_state.manual_start, rows, cols
        )
        default_goal = clamp_point(st.session_state.manual_goal, rows, cols)
        if default_goal == st.session_state.manual_start:
            default_goal = (rows - 1, cols - 1)
            if default_goal == st.session_state.manual_start:
                default_goal = (rows - 1, max(0, cols - 2))
        st.session_state.manual_goal = default_goal
        st.session_state.draft_start = clamp_point(
            st.session_state.draft_start, rows, cols
        )
        st.session_state.draft_goal = clamp_point(
            st.session_state.draft_goal, rows, cols
        )

        if mode in (
            "Rintangan Acak, Titik Manual",
            "Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)",
        ):
            st.caption(
                "Catatan: Posisi rintangan acak terkunci pada Seed Acak saat ini (hanya tertimpa jika Start/Goal diletakkan di atasnya, atau diacak ulang saat Seed berubah)."
            )
        st.markdown("**Pilih Titik Langsung di Grid**")
        if mode == "Semua Manual":
            p1, p2, p3 = st.columns(3)
            with p1:
                if st.button(
                    "Set Start"
                    + (" ✓" if st.session_state.pick_target == "start" else ""),
                    type=(
                        "primary"
                        if st.session_state.pick_target == "start"
                        else "secondary"
                    ),
                    use_container_width=True,
                ):
                    st.session_state.pick_target = "start"
                    st.session_state.draft_start = st.session_state.manual_start
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with p2:
                if st.button(
                    "Set Goal"
                    + (" ✓" if st.session_state.pick_target == "goal" else ""),
                    type=(
                        "primary"
                        if st.session_state.pick_target == "goal"
                        else "secondary"
                    ),
                    use_container_width=True,
                ):
                    st.session_state.pick_target = "goal"
                    st.session_state.draft_goal = st.session_state.manual_goal
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with p3:
                if st.button(
                    "Set Rintangan"
                    + (" ✓" if st.session_state.pick_target == "obstacle" else ""),
                    type=(
                        "primary"
                        if st.session_state.pick_target == "obstacle"
                        else "secondary"
                    ),
                    use_container_width=True,
                ):
                    st.session_state.pick_target = "obstacle"
                    st.session_state.draft_obstacles = set(
                        st.session_state.saved_obstacles
                    )
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
        else:
            if st.session_state.pick_target == "obstacle":
                st.session_state.pick_target = None
            p1, p2 = st.columns(2)
            with p1:
                if st.button(
                    "Set Start"
                    + (" ✓" if st.session_state.pick_target == "start" else ""),
                    type=(
                        "primary"
                        if st.session_state.pick_target == "start"
                        else "secondary"
                    ),
                    use_container_width=True,
                ):
                    st.session_state.pick_target = "start"
                    st.session_state.draft_start = st.session_state.manual_start
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with p2:
                if st.button(
                    "Set Goal"
                    + (" ✓" if st.session_state.pick_target == "goal" else ""),
                    type=(
                        "primary"
                        if st.session_state.pick_target == "goal"
                        else "secondary"
                    ),
                    use_container_width=True,
                ):
                    st.session_state.pick_target = "goal"
                    st.session_state.draft_goal = st.session_state.manual_goal
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()

        shown_start = (
            st.session_state.draft_start
            if st.session_state.pick_target == "start"
            else st.session_state.manual_start
        )
        shown_goal = (
            st.session_state.draft_goal
            if st.session_state.pick_target == "goal"
            else st.session_state.manual_goal
        )

        st.markdown(
            f"""
            <div class="point-strip">
                <span class="badge-start">Start (S): {shown_start}</span>
                <span class="badge-goal">Goal (G): {shown_goal}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.session_state.pick_target == "start":
            st.info(
                f"Mode pilih Start aktif: klik sel bebas pada grid "
                f"(dipilih: **{st.session_state.draft_start}**), lalu klik **Simpan Start**."
            )
            s1, s2 = st.columns(2)
            with s1:
                if st.button("Simpan Start", type="primary", use_container_width=True):
                    st.session_state.manual_start = st.session_state.draft_start
                    if mode == "Semua Manual" and st.session_state.manual_start in st.session_state.saved_obstacles:
                        st.session_state.saved_obstacles = [
                            pt for pt in st.session_state.saved_obstacles if pt != st.session_state.manual_start
                        ]
                        st.session_state.draft_obstacles = set(st.session_state.saved_obstacles)
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with s2:
                if st.button("Batal Start", type="secondary", use_container_width=True):
                    st.session_state.draft_start = st.session_state.manual_start
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()

        elif st.session_state.pick_target == "goal":
            st.info(
                f"Mode pilih Goal aktif: klik sel bebas pada grid "
                f"(dipilih: **{st.session_state.draft_goal}**), lalu klik **Simpan Goal**."
            )
            s1, s2 = st.columns(2)
            with s1:
                if st.button("Simpan Goal", type="primary", use_container_width=True):
                    st.session_state.manual_goal = st.session_state.draft_goal
                    if mode == "Semua Manual" and st.session_state.manual_goal in st.session_state.saved_obstacles:
                        st.session_state.saved_obstacles = [
                            pt for pt in st.session_state.saved_obstacles if pt != st.session_state.manual_goal
                        ]
                        st.session_state.draft_obstacles = set(st.session_state.saved_obstacles)
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with s2:
                if st.button("Batal Goal", type="secondary", use_container_width=True):
                    st.session_state.draft_goal = st.session_state.manual_goal
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()

        elif st.session_state.pick_target == "obstacle" and mode == "Semua Manual":
            st.info(
                f"Mode pilih rintangan aktif: klik sel pada grid untuk menambah/menghapus `#` "
                f"(dipilih: **{len(st.session_state.draft_obstacles)}**), lalu klik **Simpan Rintangan**."
            )
            s1, s2 = st.columns(2)
            with s1:
                if st.button(
                    "Simpan Rintangan", type="primary", use_container_width=True
                ):
                    ordered = sorted(st.session_state.draft_obstacles)
                    st.session_state.saved_obstacles = ordered
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()
            with s2:
                if st.button(
                    "Batal Rintangan", type="secondary", use_container_width=True
                ):
                    st.session_state.draft_obstacles = set(
                        st.session_state.saved_obstacles
                    )
                    st.session_state.pick_target = None
                    st.session_state.pick_feedback = None
                    st.session_state.bfs_solved = False
                    st.rerun()

    if mode in ("Semua Acak", "Rintangan Acak, Titik Manual"):
        density = st.slider(
            "Kepadatan Rintangan Acak",
            min_value=0.0,
            max_value=0.6,
            value=0.20,
            step=0.05,
        )
    elif mode == "Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)":
        max_obs = max(0, rows * cols - 2)
        obstacle_count = int(
            st.number_input(
                "Jumlah Rintangan",
                min_value=0,
                max_value=max_obs,
                value=min(20, max_obs),
                step=1,
            )
        )
    elif mode == "Semua Manual":
        active_manual_obs = [
            pt
            for pt in st.session_state.saved_obstacles
            if pt != st.session_state.manual_start and pt != st.session_state.manual_goal
        ]
        obs_body = (
            "<br>".join(f"{r},{c}" for r, c in active_manual_obs)
            if active_manual_obs
            else "<em>(Tidak ada rintangan tersimpan)</em>"
        )
        st.markdown(
            f"""
            <div style="margin-bottom:0.35rem;font-weight:600;color:#0f172a;">
                Koordinat Rintangan Tersimpan (baris,kolom)
            </div>
            <div style="
                background-color:#f8fafc;
                color:#0f172a;
                border:1px solid #cbd5e1;
                border-radius:8px;
                padding:0.65rem 0.8rem;
                font-family:monospace;
                font-size:0.88rem;
                line-height:1.45;
                max-height:180px;
                overflow-y:auto;
            ">{obs_body}</div>
            """,
            unsafe_allow_html=True,
        )

    # Reset solved state automatically when scenario parameters change
    current_scenario_key = build_scenario_key(
        rows=rows,
        cols=cols,
        mode=mode,
        seed_val=seed_val,
        density=float(density),
        obstacle_count=obstacle_count,
        is_manual_points=is_manual_points,
    )
    if st.session_state.scenario_key != current_scenario_key:
        st.session_state.scenario_key = current_scenario_key
        st.session_state.bfs_solved = False

    btn_run, btn_reset = st.columns(2)
    with btn_run:
        if st.button("Jalankan BFS", type="primary", use_container_width=True):
            if st.session_state.pick_target == "start":
                st.session_state.manual_start = st.session_state.draft_start
            elif st.session_state.pick_target == "goal":
                st.session_state.manual_goal = st.session_state.draft_goal
            elif st.session_state.pick_target == "obstacle" and mode == "Semua Manual":
                ordered = sorted(st.session_state.draft_obstacles)
                st.session_state.saved_obstacles = ordered
            st.session_state.pick_target = None
            st.session_state.pick_feedback = None
            st.session_state.scenario_key = build_scenario_key(
                rows=rows,
                cols=cols,
                mode=mode,
                seed_val=seed_val,
                density=float(density),
                obstacle_count=obstacle_count,
                is_manual_points=is_manual_points,
            )
            st.session_state.bfs_solved = True
            st.rerun()
    with btn_reset:
        if st.button("Reset Simulasi", type="secondary", use_container_width=True):
            st.session_state.bfs_solved = False
            st.session_state.pick_target = None
            st.session_state.pick_feedback = None
            st.session_state.draft_start = st.session_state.manual_start
            st.session_state.draft_goal = st.session_state.manual_goal
            st.session_state.draft_obstacles = set(st.session_state.saved_obstacles)
            st.rerun()

st.markdown('<span class="sync-btn-marker"></span>', unsafe_allow_html=True)
st.button("SYNC_PICK", key="sync_pick_btn")

with right_view:
    st.subheader("Visualisasi & Hasil Pencarian")

    try:
        manual_obs_list = (
            [
                pt
                for pt in st.session_state.saved_obstacles
                if pt != st.session_state.manual_start and pt != st.session_state.manual_goal
            ]
            if mode == "Semua Manual"
            else None
        )
        manual_obs_set = set(manual_obs_list) if manual_obs_list is not None else None
        active_start_arg = (
            (
                st.session_state.draft_start
                if st.session_state.pick_target == "start"
                else st.session_state.manual_start
            )
            if is_manual_points
            else None
        )
        active_goal_arg = (
            (
                st.session_state.draft_goal
                if st.session_state.pick_target == "goal"
                else st.session_state.manual_goal
            )
            if is_manual_points
            else None
        )

        grid, resolved_start, resolved_goal = generate_grid(
            rows=rows,
            cols=cols,
            mode=mode,
            start=active_start_arg,
            goal=active_goal_arg,
            density=float(density),
            obstacle_count=obstacle_count,
            manual_obstacles=manual_obs_set,
            seed=seed_val,
        )

        qp = st.query_params
        if (
            is_manual_points
            and st.session_state.pick_target is not None
            and not st.session_state.bfs_solved
            and "pick" in qp
        ):
            pick_raw = qp.get("pick", "")
            seq_raw = qp.get("seq", "")
            if seq_raw and seq_raw != st.session_state.last_seq:
                st.session_state.last_seq = seq_raw
                try:
                    r_str, c_str = pick_raw.split(",", 1)
                    cr, cc = int(r_str), int(c_str)
                    if 0 <= cr < rows and 0 <= cc < cols:
                        clicked_pos = (cr, cc)
                        cell_is_wall = grid[cr][cc] == 1
                        st.session_state.pick_feedback = None

                        if st.session_state.pick_target == "obstacle":
                            if (
                                clicked_pos == resolved_start
                                or clicked_pos == resolved_goal
                            ):
                                st.session_state.pick_feedback = (
                                    f"Sel ({cr},{cc}) dipakai Start/Goal. Tidak bisa jadi rintangan."
                                )
                            elif clicked_pos in st.session_state.draft_obstacles:
                                st.session_state.draft_obstacles.remove(clicked_pos)
                            else:
                                st.session_state.draft_obstacles.add(clicked_pos)
                        elif cell_is_wall and mode == "Semua Manual":
                            st.session_state.pick_feedback = (
                                f"Sel ({cr},{cc}) adalah rintangan (#). Hapus rintangan dulu atau pilih sel bebas."
                            )
                        elif st.session_state.pick_target == "start":
                            if clicked_pos == resolved_goal:
                                st.session_state.pick_feedback = (
                                    f"Start tidak boleh sama dengan Goal ({resolved_goal})."
                                )
                            else:
                                st.session_state.draft_start = clicked_pos
                        elif st.session_state.pick_target == "goal":
                            if clicked_pos == resolved_start:
                                st.session_state.pick_feedback = (
                                    f"Goal tidak boleh sama dengan Start ({resolved_start})."
                                )
                            else:
                                st.session_state.draft_goal = clicked_pos

                        st.session_state.bfs_solved = False
                        try:
                            st.query_params.clear()
                        except Exception:
                            pass
                        st.rerun()
                except ValueError:
                    pass

        render_legend()

        is_picking_now = (
            is_manual_points
            and not st.session_state.bfs_solved
            and st.session_state.pick_target is not None
        )

        if is_picking_now:
            if st.session_state.pick_target == "obstacle":
                st.caption(
                    "Klik sel pada grid untuk menambah/menghapus **Rintangan (`#`)**, lalu klik **Simpan Rintangan**."
                )
            elif st.session_state.pick_target == "start":
                st.caption(
                    "Klik sel bebas pada grid untuk memilih **Start (S)**, lalu klik **Simpan Start**."
                )
            else:
                st.caption(
                    "Klik sel bebas pada grid untuk memilih **Goal (G)**, lalu klik **Simpan Goal**."
                )

            if st.session_state.pick_feedback:
                st.warning(st.session_state.pick_feedback)

            st.markdown(
                render_grid_html(
                    grid=grid,
                    start=resolved_start,
                    goal=resolved_goal,
                    visited_order=[],
                    path=[],
                    interactive=True,
                    pick_target=st.session_state.pick_target,
                    draft_obstacles=st.session_state.draft_obstacles,
                ),
                unsafe_allow_html=True,
            )

            validate_points(grid, resolved_start, resolved_goal, check_free=False)
            st.markdown("")
            st.info(
                f"Pratinjau pilihan sementara: `Start = {resolved_start}`, `Goal = {resolved_goal}`. "
                "Tekan tombol **Simpan** di panel kiri untuk mengonfirmasi."
            )
        else:
            validate_points(grid, resolved_start, resolved_goal, check_free=False)
            if not st.session_state.bfs_solved:
                st.markdown(
                    render_grid_html(grid, resolved_start, resolved_goal, [], []),
                    unsafe_allow_html=True,
                )
                st.markdown("")
                sr, sc = resolved_start
                gr, gc = resolved_goal
                if grid[sr][sc] == 1 or grid[gr][gc] == 1:
                    st.warning(
                        "Titik Start atau Goal saat ini berada di atas sel rintangan (#). "
                        "Pindahkan titik atau ubah rintangan sebelum menjalankan BFS."
                    )
                else:
                    st.info(
                        f"Pratinjau grid **{rows}×{cols}** siap (`Start = {resolved_start}`, `Goal = {resolved_goal}`). "
                        "Klik **Jalankan BFS** untuk mencari rute terpendek."
                    )
            else:
                outcome = bfs_shortest_path(grid, resolved_start, resolved_goal)
                st.markdown(
                    render_grid_html(
                        grid,
                        resolved_start,
                        resolved_goal,
                        outcome["visited_order"],
                        outcome["path"],
                    ),
                    unsafe_allow_html=True,
                )

                st.markdown("")
                k1, k2, k3 = st.columns(3)
                k1.metric("Jumlah Langkah", outcome["steps"] if outcome["found"] else "-")
                k2.metric("Simpul Dikunjungi", outcome["visited_count"])
                k3.metric("Waktu Eksekusi", f"{outcome['execution_time_ms']:.4f} ms")

                if outcome["found"]:
                    st.success(
                        f"Rute terpendek ditemukan dari {resolved_start} ke {resolved_goal} "
                        f"dengan **{outcome['steps']} langkah** (biaya seragam = 1 per langkah) "
                        f"setelah mengekspansi **{outcome['visited_count']} simpul** secara level-by-level."
                    )
                    with st.expander("Detail Koordinat Rute Terpendek"):
                        st.write(" → ".join(str(pt) for pt in outcome["path"]))
                else:
                    st.warning(
                        f"Tidak ada jalur valid dari {resolved_start} ke {resolved_goal} pada konfigurasi rintangan saat ini. "
                        f"BFS telah memeriksa seluruh **{outcome['visited_count']} simpul** yang dapat dijangkau sebelum antrean FIFO kosong."
                    )
    except Exception as exc:
        st.error(f"Validasi gagal: {exc}")