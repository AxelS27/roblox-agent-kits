# Roblox & Blender 3D Agent Kits — Complete Guide

Panduan praktis dari nol sampai aset 3D siap masuk ke Roblox Studio menggunakan **11 skills** di repo ini.

---

## 1. Prerequisites & Setup

### A. Install Skills ke Project
```bash
npx skills add AxelS27/roblox-agent-kits
```
Atau copy folder `skills/` ke `.agents/skills/` di workspace project kamu (atau `~/.agents/skills/` untuk global).

### B. Blender 5.x + MCP
1. Install **Blender 5.2 LTS / 5.3+**.
2. Install addon **MCP for Blender** (`uvx mcp-for-blender install-addon`) lalu aktifkan di **Preferences → Add-ons**.
3. Di 3D Viewport tekan `N` → **MCP for Blender → Start MCP Server** (`localhost:9876`).
4. Pastikan Python environment memiliki `Pillow` (`pip install pillow`) untuk `ruler_overlay.py` & `compose_review.py`.

### C. Roblox Studio + MCP
1. Buka Roblox Studio dan pastikan **Roblox Studio MCP** terhubung.
2. Untuk proyek baru atau proyek yang sudah besar, jalankan `roblox-intent-layer` agar agent membuat `AGENTS.md` + `context/` sehingga sesi berikutnya langsung paham struktur game tanpa scan ulang.

---

## 2. Routing: Pilih Skill yang Tepat

| Kebutuhan | Skill Utama |
| :--- | :--- |
| **Prop hero, senjata, kendaraan, karakter** dari concept art | `blender-image-to-3d` |
| **Bangunan enterable, rumah multi-ruangan, modular kit** | `blender-modular-kit-recipe` |
| **Hard-surface presisi** dari blueprint/foto via live BlenderMCP | `reference-modeling` |
| **Pohon & vegetasi low-poly** | `lowpoly-tree-generation` |
| **Environment, terrain, & komposisi scene** | `environment-artist` |
| **Texturing AI berbasis UV layout** | `uv-guided-texturing` |
| **Optimasi tri budget, LOD, & collision** | `game-asset-modeling` |
| **Blockout map Roblox berbasis grid** | `roblox-map-grid-blockout` |
| **Art direction, lighting, skybox, & set dressing** | `roblox-stylized-art-direction` |
| **Verifikasi visual wajib di Studio** | `roblox-visual-verification` |
| **Dokumentasi arsitektur game (`AGENTS.md`)** | `roblox-intent-layer` |

---

## 3. Workflow Standar: Concept Art → Blender → Roblox Studio

### Step 1: Ruler-First (Wajib Sebelum Modeling)
Jangan biarkan AI menebak ukuran dari gambar. Tempelkan penggaris terkalibrasi dulu:
```bash
python skills/blender-image-to-3d/scripts/ruler_overlay.py \
  --ref asset/ref/front.png \
  --out asset/ref/front_ruler.png \
  --height-m 1.85
```
Baca proporsi & posisi part langsung dari tick `0–100%` dan skala meter sebelum menulis kode `bpy`.

### Step 2: Blockout & Auto-Camera Calibration
1. Bangun massa utama di skala asli (`1 Roblox stud = 0.28 m`).
2. Untuk concept art 3/4, cari sudut kamera otomatis (jangan menebak):
   ```bash
   blender --background --python skills/blender-image-to-3d/scripts/find_ref_cam.py -- \
     --blend asset_master.blend --ref asset/ref/concept.png --collections LOW --out review/ref_cam.json
   ```
3. Render & ukur siluet + **Red/Blue DIFF map** + **left/right edge deltas**:
   ```bash
   blender --background --python skills/blender-image-to-3d/scripts/review_render.py -- \
     --blend asset_master.blend --out review/02_blockout --mode partid --ref-cam <AZ> <EL> <LENS>
   python skills/blender-image-to-3d/scripts/compose_review.py \
     --ref asset/ref/concept.png --render review/02_blockout/partid_ref.png \
     --out review/02_blockout/compare.png --measure
   ```
   - **Merah** = render kebesaran/overhang.
   - **Biru** = bagian referensi yang kurang.
   - Gunakan `--mode partid` untuk mengecek posisi detail interior (pintu, jendela, engsel, panel).

### Step 3: Forms, Topology & UV-Guided Texturing
- Gunakan **semantic selection** (berdasarkan normal/bbox/tag), bukan raw `bm.faces[i]`.
- Untuk kurva/profil rumit, ekstrak kontur langsung via `reference-modeling/scripts/trace_profile.py`.
- Sebelum bake penuh `1024²`/`2048²`, lakukan **Fast Diagnostic Bake** (`512px`, 8 samples) untuk cek normal & UV.
- Jika memakai AI painting (`uv-guided-texturing`), minta hasil **flat matte** tanpa teks maupun *baked specular shine*.

### Step 4: Export & Verifikasi di Roblox Studio
1. Pastikan memenuhi `roblox-handoff-checklist.md`:
   - `<= 20.000` tris per MeshPart, watertight (`0` non-manifold, `0` inside-out islands).
   - 1 UV set di `0–1`.
   - **Tanpa packed ORM** — ekspor `ColorMap`, `NormalMap` (**OpenGL `+Y`**), `RoughnessMap`, dan `MetalnessMap` terpisah.
2. Export `.glb` (utama) atau `.fbx` (`FBX Unit Scale`, `Add Leaf Bones = Off`).
3. Setelah masuk ke Roblox Studio, **wajib** verifikasi dengan `screen_capture` + `get_console_output` (`roblox-visual-verification`).

---

## 4. Tips Hemat Token & Akurasi Tinggi
- **Simpan Exemplar:** Setelah 1 aset/bangunan lolos QC, simpan tabel ukuran dan struktur script-nya sebagai template untuk aset serumpun berikutnya.
- **Bekerja Bertahap:** Jangan lanjut ke detail/tekstur sebelum siluet blockout lolos IoU & edge delta.
