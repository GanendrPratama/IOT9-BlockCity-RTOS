# NodeRED_Supabase_Setup.md — Node-RED 3D Web City & Supabase Setup Guide

This guide replaces Blynk with **Node-RED + Three.js 3D Web City Twin** (`http://localhost:1880/blockcity`) and **Node-RED Dashboard 2.0** (`http://localhost:1880/dashboard`), plus **Supabase PostgreSQL** historical logging.

---

## 1. Prerequisites Check (Already Installed Locally)
Your PC already has:
- Node.js `v26.13.0` and `node-red` (`C:\Users\Novanest\AppData\Roaming\npm\node-red.cmd`)
- `@flowfuse/node-red-dashboard` (`~1.36.1`) in `C:\Users\Novanest\.node-red`

---

## 2. Step 1 — Update `include/secrets.h` & Flash ESP32-1 / ESP32-2

1. Connect your laptop, **ESP32-1**, **ESP32-2**, and **ESP32-CAM** to the same 2.4 GHz Wi-Fi hotspot (`Redmi 9C`).
2. Flash **ESP32-1 (`block_a`)** first and note its printed IP address in `pio device monitor -e block_a`:
   ```powershell
   pio run -e block_a -t upload
   pio device monitor -e block_a
   ```
3. Put that IP into `MASTER_HTTP_HOST` inside `include/secrets.h` (e.g., `"192.168.43.xxx"`).
4. Flash **ESP32-2 (`block_b`)** and **ESP32-CAM (`esp32_cam`)**.

---

## 3. Step 2 — Start Node-RED & Import `nodered/flows.json`

1. Start Node-RED in PowerShell:
   ```powershell
   node-red
   ```
   *(Optional: pass your ESP32-1 IP as an environment variable before launching `node-red`:)*
   ```powershell
   $env:ESP32_1_URL="http://192.168.43.100:8080"
   node-red
   ```
2. Open the Node-RED Editor at `http://localhost:1880/`.
3. Press **`Ctrl+I`** (or Menu → **Import**), select `nodered/flows.json` from this repository, and click **Import → Deploy**.
4. *(If you didn't set `$env:ESP32_1_URL`)*: Double-click the **"Set ESP32-1 URL"** function node in the `BlockCity 3D & ESP32 Bridge` tab and update `'http://192.168.43.100:8080'` to your ESP32-1's IP, then click **Deploy**.

### Accessing the 3D City & Telemetry Dashboards
- **Interactive 3D LEGO City Twin:** Open **`http://localhost:1880/blockcity`**
  - Renders the **22×23** baseplate in 3D (Land A green top, Land B dark locked / gold unlocked bottom), all **7 building types** (`rumah`, `pltn`, `sungai`, `hutan`, `pabrik`, `gedung`, `patung_merdeka`), 24h sky/fog lighting, real-time DHT11 + MQ-02 sensor panels, speed toggles (`1× = 60s/hr`, `6× = 10s/hr`, `12× = 5s/hr`), click-to-sell inspector, and a **"Test / Simulate LEGO Placement"** drawer for testing without the camera!
  - **Built-in Simulator Fallback:** Even when ESP32-1 is unplugged, Node-RED automatically runs in **`Node-RED Sim Mode`** so you can demo or test the entire 3D web interface offline, and switches automatically to **`ESP32-1 Live`** the moment ESP32-1 responds on `/api/state`.
- **Node-RED Dashboard 2.0 Charts:** Open **`http://localhost:1880/dashboard`** for live DHT11 temperature/humidity line charts, MQ-02 ADC gauges, Happiness, and City Pollution gauges.

---

## 4. Step 3 — Supabase PostgreSQL Setup (Updated v2 Schema)

### 4.1 Apply Updated Schema (`supabase/schema.sql`)
1. Open your Supabase project (`https://supabase.com/dashboard/project/oxnijotqkrunpjbovpnm`) → **SQL Editor → New Query**.
2. If you already created the old v1 tables earlier, run the drop lines first:
   ```sql
   drop view if exists public.latest_city_status;
   drop table if exists public.city_telemetry;
   drop table if exists public.building_events;
   ```
3. Paste the entire contents of `supabase/schema.sql` and click **Run**.
   - This creates the updated `city_telemetry` (all 7 building counters, money, population, energy, happiness, pollution, game clock, Land A & Land B DHT11 + MQ-02), `building_events`, `latest_city_status`, explicit **`GRANT` permissions**, and **RLS policies**.

### 4.2 Verify REST API Ingestion from PowerShell
Make sure `SUPABASE_ANON_KEY` in `include/secrets.h` is your **`sb_publishable_...`** key, then test with **only** the `apikey` header:

```powershell
$headers = @{
    "apikey"       = "YOUR_SB_PUBLISHABLE_KEY"
    "Content-Type" = "application/json"
    "Prefer"       = "return=representation"
}
$body = @{
    game_month      = 1
    game_day        = 1
    game_hour       = 8
    money           = 1000
    population      = 10
    max_population  = 10
    happiness       = 70
    city_pollution  = 10
    land_a_temp     = 27.5
    land_a_hum      = 60.0
    land_a_mq_raw   = 350
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://oxnijotqkrunpjbovpnm.supabase.co/rest/v1/city_telemetry" -Method Post -Headers $headers -Body $body
```

If this returns the inserted row with `id: 1`, ESP32-1's `TaskSupabaseCloud` will log telemetry automatically every game-hour!
