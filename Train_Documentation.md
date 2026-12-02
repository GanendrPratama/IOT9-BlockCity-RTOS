# Train_Documentation.md — Edge Impulse FOMO Training Guide (7-Class 22×23 LEGO Grid)

This guide covers training an **Edge Impulse FOMO (Faster Objects, More Objects)** model for the **7 LEGO building types** on your **22×23** physical baseplate (`Land A: rows 0..11`, `Land B: rows 12..22`), using the dataset already collected in `raw_data/`.

---

## 1. Baseplate Layout & 7 LEGO Building Classes

Your physical rig (`raw_data/Setup.jpeg`, `raw_data/Layout.png`, `raw_data/Size_Each_Building_In_Grid.png`) maps to a **22 columns × 23 rows** stud grid:
- **Land A (Top half, `gy = 0..11`):** Managed by **ESP32-1** (unlocked at start).
- **Land B (Bottom half, `gy = 12..22`):** Managed by **ESP32-2** (unlocked for `Rp 1,500`).

### Exact 7 Classes & Footprint Specifications
Use these **exact lowercase labels** in Edge Impulse so `buildingNameToType()` in `include/city_logic.h` matches automatically:

| Edge Impulse Label | Grid Size (`W×H`) | Cost | Visual Brick Signature (`raw_data/Buildings_Type_Overhead.jpeg`) |
| :--- | :--- | :--- | :--- |
| `rumah` | `2×2` | `Rp 200` | Blue base + yellow roof block |
| `pltn` | `2×2` | `Rp 300` | Solid blue 2×2 reactor block |
| `sungai` | `4×2` | `Rp 100` | Cyan/light-blue flat 4×2 water tile |
| `hutan` | `2×1` | `Rp 100` | Bright lime-green 2×1 brick (or green + yellow tree) |
| `pabrik` | `4×2` | `Rp 300` | Lavender/gray body with red smokestack end |
| `gedung` | `4×2` | `Rp 1,000` | Red center tower flanked by cyan/blue wings |
| `patung_merdeka` | `8×2` | `Rp 5,000` | Long 8×2 multi-color monument (cyan–green–blue–cyan) |

---

## 2. Audit of Your Existing `raw_data/` Dataset

- **Files Found:** **86 unique `240×240` JPEGs** (`capture.jpg` + `capture (1).jpg` .. `capture (85).jpg`), **0 exact duplicates**.
- **Observation from `capture (15).jpg` & `capture (84).jpg`:**
  1. There is a bright **white glare spot** near the center of the glossy baseplate from overhead flash/room light. Keep `CAM_SOFT_FILL_DUTY = 0` during capture or place a thin tissue/diffuser over the flash LED during inference.
  2. Multi-building scenes (`capture (84).jpg`) show clear separation between all 7 classes—this is ideal for FOMO!
  3. **Dataset size tip:** 86 images is a great starter batch, but with **7 classes**, aim for **at least 25–35 labeled bounding boxes per class** (especially for `patung_merdeka` and `hutan`). If any class has fewer than 20 labeled boxes in Edge Impulse, capture ~40–60 more multi-building frames in `CAM_OPERATING_MODE_CAPTURE` mode with rotated/repositioned bricks.

---

## 3. Step-by-Step Edge Impulse FOMO Training

### 3.1 Upload & Label in Edge Impulse Studio
1. Create a new project in [Edge Impulse Studio](https://studio.edgeimpulse.com/) (e.g., `BlockCity_FOMO_7Class`).
2. Go to **Data acquisition → Upload data**:
   - Upload all `raw_data/capture*.jpg` files (**Leave label empty / "Select in labeling queue"**), split **80% Training / 20% Testing**.
3. Open **Labeling queue**:
   - Draw tight bounding boxes around every LEGO building visible in each photo using the exact 7 labels: `rumah`, `pltn`, `sungai`, `hutan`, `pabrik`, `gedung`, `patung_merdeka`.
   - Leave empty white baseplate studs unlabeled (FOMO learns them as background).

### 3.2 Create Impulse & Train FOMO
1. Open **Impulse design → Create impulse**:
   - **Image data:** `96 × 96` px, Resize mode = **Squash** (matches your `240×240` square OV2640 output).
   - **Processing block:** **Image** (Color depth = **RGB**).
   - **Learning block:** **Object Detection (Images)** → Select **FOMO (Faster Objects, More Objects) MobileNetV2 0.35**.
2. Click **Image → Save parameters → Generate features**.
3. Open **Object detection**:
   - **Training cycles:** `80`
   - **Learning rate:** `0.001`
   - **Batch size:** `32`
   - **Data augmentation:** **Enabled** (critical to handle slight lighting/position shifts).
   - Click **Start training** and verify per-class **F1-score ≥ 80%** (run **Model testing → Classify all** to inspect confusion matrix).

---

## 4. Deploy Back to ESP32-CAM

1. Go to **Deployment → Arduino library**.
2. Choose **Quantized (int8)** with **EON Compiler** enabled and click **Build**.
3. Extract the downloaded `.zip` into `lib/` in this repo (so `lib/<ProjectName>_inferencing/src/<ProjectName>_inferencing.h` exists).
4. Edit `src/esp32_cam/fomo_config.h`:
   ```cpp
   #define CAM_MODE CAM_OPERATING_MODE_INFERENCE
   #define USE_EDGE_IMPULSE_FOMO 1
   ```
5. In `src/esp32_cam/main_cam.cpp`, update line 18 to match your exact header name:
   ```cpp
   #include <Your_Project_inferencing.h>
   ```
6. Update `MASTER_HTTP_HOST` in `include/secrets.h` to ESP32-1's IP on `Redmi 9C`, then flash:
   ```powershell
   pio run -e esp32_cam -t upload
   pio device monitor -e esp32_cam
   ```

---

## 5. Calibration & Troubleshooting

- **Grid alignment (`src/esp32_cam/board_mapper.h`):** If detected `(gx, gy)` coordinates are slightly shifted from the physical studs, open `http://<CAM_IP>/` and adjust `DEFAULT_BOARD_RECT = {minX, maxX, minY, maxY}` so the green (`Land A`) and yellow (`Land B`) boxes align tightly with the baseplate edges.
- **Center flash glare:** If FOMO misses bricks placed in the center, set `CAM_SOFT_FILL_DUTY = 0` in `src/esp32_cam/fomo_config.h` and rely on ambient room light.
