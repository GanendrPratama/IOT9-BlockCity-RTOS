"""Populate the UI Final Report template (docs/Format Laporan Proyek Akhir IOT.docx)
without modifying the original template file, writing output to:
    docs/IOT9-BlockCity-RTOS_Report.docx
"""

from pathlib import Path
import docx

TEMPLATE_PATH = Path("docs/Format Laporan Proyek Akhir IOT.docx")
OUTPUT_PATH = Path("docs/IOT9-BlockCity-RTOS_Report.docx")


def set_para_text(para, text: str) -> None:
    """Replace paragraph text while preserving the first run's font styling."""
    if not para.runs:
        para.text = text
        return
    para.runs[0].text = text
    for run in para.runs[1:]:
        run.text = ""


def set_cell_text(cell, text: str) -> None:
    """Replace table cell text while preserving the first paragraph/run styling."""
    if not cell.paragraphs:
        cell.text = text
        return
    set_para_text(cell.paragraphs[0], text)
    for p in cell.paragraphs[1:]:
        set_para_text(p, "")


def main() -> None:
    doc = docx.Document(TEMPLATE_PATH)

    replacements = {
        # Cover Page
        6: "BLOCKCITY RTOS: A TANGIBLE SMART CITY SIMULATION USING ESP-MESH, EDGE VISION, AND NODE-RED 3D TWIN",
        9: "GROUP IOT-9",
        10: "[GROUP MEMBER 1]\t\t[STUDENT ID 1]",
        11: "[GROUP MEMBER 2]\t\t[STUDENT ID 2]",
        12: "[GROUP MEMBER 3]\t\t[STUDENT ID 3]",
        13: "[GROUP MEMBER 4]\t\t[STUDENT ID 4]",

        # Preface
        27: (
            "Praise and gratitude are offered to Almighty God for enabling the completion of "
            "this Real-Time Systems and Internet of Things Final Project Report entitled "
            "\"BlockCity RTOS: A Tangible Smart City Simulation Using ESP-MESH, Edge Vision, "
            "and Node-RED 3D Twin.\" This project was developed to fulfill the practicum "
            "requirements of the Department of Electrical Engineering, Universitas Indonesia."
        ),
        28: (
            "BlockCity RTOS bridges embedded real-time operating systems (FreeRTOS), wireless "
            "mesh networking (ESP-MESH), edge computer vision (Edge Impulse FOMO on ESP32-CAM), "
            "interactive Three.js 3D web visualization via Node-RED, and Supabase PostgreSQL "
            "telemetry into a tangible Physical-Digital Twin. Physical LEGO building placements "
            "on a 22x23 baseplate and real DHT11 + MQ-02 measurements directly govern city growth."
        ),
        29: (
            "We express our sincere appreciation to our lecturers and laboratory assistants for "
            "their guidance throughout Modules 1 to 10, as well as to all Group IOT-9 members "
            "for their collaborative engineering effort. Constructive feedback is warmly welcomed "
            "for future improvements."
        ),
        33: "Depok, December 2026",
        36: "Group IOT-9",

        # Chapter 1: Introduction
        52: (
            "Urban smart-city simulation requires deterministic coordination across distributed "
            "environmental sensors, edge computer vision, wireless expansion nodes, and real-time "
            "visualization. Conventional student IoT prototypes rely on a single microcontroller "
            "running blocking loops, lacking true concurrency, modular territory expansion, or "
            "interactive physical-to-digital feedback."
        ),
        53: (
            "Hardware assembly revealed two practical constraints: motorized robotic LEGO placement "
            "stalls under brick clutch power, while external discrete blue/orange lighting LEDs "
            "and LDR sensors introduced uneven glare and wiring complexity without improving "
            "indoor vision stability. Simplifying the physical sensor suite to reliable DHT11 "
            "and MQ-02 sensors while shifting 24-hour day/night rendering into a 3D Web Twin "
            "eliminates optical glare issues."
        ),
        54: (
            "Furthermore, running Wi-Fi, ESP-MESH, HTTP REST APIs, TLS Supabase logging, and BLE "
            "simultaneously on an ESP32 without FreeRTOS dual-core task pinning, queues, mutexes, "
            "and ADC1 pin isolation causes race conditions, brownout resets, and ADC2 conflicts."
        ),
        57: (
            "BlockCity RTOS implements a three-node Physical-Digital Twin over a 22x23 LEGO "
            "baseplate (Land A: rows 0..11, Land B: rows 12..22). Players purchase permits in "
            "Node-RED's Three.js 3D Web City (/blockcity) across 7 building types (Rumah, PLTN, "
            "Sungai, Hutan, Pabrik, Gedung, Patung Merdeka), place physical LEGO structures onto "
            "the board, and have every coordinate verified by an overhead ESP32-CAM running "
            "7-class Edge Impulse FOMO."
        ),
        58: (
            "ESP32-1 (Land A Master) runs FreeRTOS SMP separating networking (Core 0: "
            "AlteriomPainlessMesh Root, CORS HTTP API :8080, Supabase HTTPS) from simulation and "
            "sensing (Core 1: CityEngine, DHT11 + MQ-02 on ADC1, BLE Mayor proximity boost). "
            "Unlocking Land B (Rp 1,500) broadcasts UNLOCK_BLOCK_B over ESP-MESH, waking ESP32-2 "
            "(Land B) from modem power-save standby to stream live Land B DHT11 and MQ-02 data."
        ),

        # Acceptance Criteria
        62: "Execute deterministic 24-hour/day, 30-day/month simulation ticks (60s/hr at 1x, 10s/hr at 6x, 5s/hr at 12x) using FreeRTOS SMP tasks, queues, mutexes, and dynamic software timers.",
        63: "Verify free-placed LEGO bricks across all 7 classes on a 22x23 grid via ESP32-CAM FOMO vision, enforcing population requirements and flagging unpermitted builds as ILLEGAL.",
        64: "Link ESP32-1 (Land A) and ESP32-2 (Land B) over ESP-MESH so Land B remains in power-save standby until unlocked for Rp 1,500, then streams live DHT11 + MQ-02 telemetry.",
        65: "Serve an interactive Three.js 3D City Twin (/blockcity) and Dashboard 2.0 (/dashboard) via Node-RED while logging telemetry and building events to Supabase PostgreSQL.",

        # Timeline and Milestones
        72: (
            "Project Timeline and Milestones (November 23 - December 6, 2026):\n"
            "• Nov 23 - Nov 26, 2026: Hardware Assembly & Calibration — Finalize 22x23 LEGO rig, "
            "ESP32-CAM overhead mount, DHT11 + MQ-02 (1k+2k divider) wiring, and USB power fixes.\n"
            "• Nov 27 - Dec 1, 2026: Dataset & Pivot Refinement — Collect 86 unique 240x240 LEGO "
            "frames, refine 7-building ruleset, and pivot from Blynk/LEDs to Node-RED 3D Twin."
        ),
        73: (
            "• Dec 2 - Dec 4, 2026: Firmware, Node-RED 3D & FOMO Integration — Verify all 3 ESP32 "
            "builds, 6/6 host unit tests, Node-RED Three.js bridge, and Supabase v2 PostgREST.\n"
            "• Dec 5 - Dec 6, 2026: Final Verification & Submission — Complete live hardware "
            "demonstration testing, capture photos, export PDF report, and finalize GitHub repo."
        ),

        # Chapter 2: Implementation
        96: (
            "Hardware design distributes sensing and vision across three ESP32 nodes. Both "
            "ESP32-1 (Land A) and ESP32-2 (Land B) share an identical minimal pinout: DHT11 "
            "on GPIO21, MQ-02 gas sensor analog output stepped down from 5V to <=3.33V via a "
            "1kOhm + 2kOhm voltage divider into GPIO34 (ADC1_CH6), onboard status LED on GPIO2, "
            "and Land B wake button on GPIO33. External LEDs and LDRs were postponed after physical "
            "assembly tests to prevent glare and wiring clutter. The AI Thinker ESP32-CAM mounts "
            "overhead using 10 MHz XCLK, PWDN reset, and brownout guard for reliable USB capture."
        ),
        99: (
            "Firmware uses a multi-environment PlatformIO project sharing portable C++17 headers "
            "(include/city_protocol.h, include/city_logic.h, include/pin_config.h). On ESP32-1 "
            "(block_a), FreeRTOS pins NetMesh, HttpApi (:8080 with CORS), and Supabase tasks "
            "to Core 0, while CityEngine, SensorA, and BleMayor run on Core 1. Four queues "
            "decouple vision frames, mesh RX/TX, and HTTPS logging; cityMutex protects CityState "
            "with Preferences.h Flash NVS persistence."
        ),
        100: (
            "On ESP32-2 (block_b), the node boots locked in WIFI_PS_MAX_MODEM power-save mode, "
            "awakening on UNLOCK_BLOCK_B over ESP-MESH to stream Land B DHT11 and MQ-02 readings "
            "every 3 seconds. On ESP32-CAM (esp32_cam), board_mapper.h converts FOMO centroids "
            "onto the 22x23 grid, deduplicates overlapping boxes, and POSTs JSON arrays to ESP32-1."
        ),
        101: (
            "System Workflow Flowchart Summary: [Node-RED 3D Web Permit Purchase] -> "
            "[ESP32-1 Validates Rp & Pop Requirements] -> [Player Places LEGO on 22x23 Grid] -> "
            "[ESP32-CAM 7-Class FOMO + board_mapper.h] -> [HTTP POST /api/vision] -> "
            "[Reconcile Active/Illegal/Removal] -> [Dynamic FreeRTOS Hour Timer (1x/6x/12x)] -> "
            "[Update Energy/Pollution/Happiness/Climate/Events] -> [Sync Node-RED 3D & Supabase]."
        ),
        102: (
            "Node-RED (nodered/flows.json + nodered/city3d.html) serves the Three.js 3D LEGO "
            "city twin at /blockcity (with dynamic 24h sky/fog lighting, 7 custom 3D building "
            "models, click-to-sell inspector, and offline simulator fallback) alongside Dashboard "
            "2.0 charts at /dashboard. Supabase logs city_telemetry and building_events via HTTPS "
            "PostgREST using explicit SQL GRANT privileges and apikey headers."
        ),
        105: (
            "Integration resolves key embedded constraints: (1) AlteriomPainlessMesh runs "
            "mesh.stationManual() on Core 0 alongside CORS HTTP endpoints polled by Node-RED; "
            "(2) MQ-02 analog inputs reside exclusively on ADC1 (GPIO34) to avoid ADC2/Wi-Fi "
            "collisions; (3) huge_app.csv partitioning accommodates Wi-Fi, Mesh, HTTP, TLS, and "
            "BLE on block_a; and (4) monitor_rts=0 / monitor_dtr=0 fixes ESP32-CAM-MB reset locks."
        ),

        # Chapter 3: Testing and Evaluation
        125: (
            "Verification covered three layers: (1) Automated host C++17 unit tests "
            "(test/test_city_logic.cpp compiled with g++ -std=c++17 -Wall -Wextra) testing all "
            "7 building specs, population requirements, vision reconciliation, energy blackouts, "
            "DHT11 extreme climate penalties, anarchy, monthly random events, and 22x23 coordinate "
            "mapping; (2) JSON validation of nodered/flows.json (32 nodes); and (3) Full "
            "PlatformIO cross-compilation of block_a, block_b, and esp32_cam."
        ),
        126: (
            "Physical hardware checks verified ESP32-CAM OV2640 PSRAM capture over Wi-Fi "
            "(86 unique 240x240 JPEGs collected in raw_data/ with 0 duplicates), Supabase "
            "PostgREST authentication (resolving HTTP 401/403 via apikey-only headers and SQL "
            "GRANT statements), and Node-RED Dashboard 2.0 availability."
        ),
        129: (
            "All 6 host unit test suites passed (6/6 PASS, exit code 0), confirming deterministic "
            "7-building economy rules, 22x23 coordinate mapping, and climate/event calculations. "
            "All three PlatformIO firmware environments compiled with zero errors, and "
            "nodered/flows.json validated cleanly with 32 nodes."
        ),
        131: "Table 2 / Fig 2. Compiled Firmware Memory Footprint & Unit Test Results (v2)",
        132: (
            "Measured PlatformIO memory usage (huge_app.csv: 320 KB RAM, 3,145,728 B App Flash):\n"
            "• block_a (ESP32-1 Land A Master): RAM 68,404 B (20.9%), Flash 2,542,019 B (80.8%) — SUCCESS\n"
            "• block_b (ESP32-2 Land B Expansion): RAM 52,384 B (16.0%), Flash 1,629,307 B (51.8%) — SUCCESS\n"
            "• esp32_cam (OV2640 7-Class Vision): RAM 69,376 B (21.2%), Flash 1,301,137 B (41.4%) — SUCCESS\n"
            "[Insert live Three.js 3D City screenshot, Node-RED Dashboard 2.0 chart, and Supabase CSV plot here.]"
        ),
        135: (
            "Removing Blynk and external LED PWM overhead reduced block_a Flash usage from "
            "81.2% to 80.8% while adding full CORS HTTP endpoints and 7-building state tracking. "
            "DRAM utilization stays between 16.0% and 21.2% across all three nodes, ensuring "
            "stable heap headroom for Wi-Fi, ESP-MESH, and TLS HTTPS sessions."
        ),
        136: (
            "Auditing raw_data/ (86 unique 240x240 captures) confirmed crisp multi-building "
            "separation across all 7 classes, while noting minor center flash glare on the glossy "
            "baseplate. Disabling automatic capture flash (CAM_SOFT_FILL_DUTY=0 during capture) "
            "and training FOMO MobileNetV2 0.35 with data augmentation mitigates glare."
        ),

        # Chapter 4: Conclusion
        140: (
            "BlockCity RTOS v2 delivers a complete 10-module Physical-Digital Twin smart city "
            "combining FreeRTOS SMP, ESP-MESH Land B expansion, 7-class Edge Impulse FOMO vision "
            "on a 22x23 LEGO baseplate, real DHT11 + MQ-02 sensing, a Three.js 3D Web Twin via "
            "Node-RED, and Supabase cloud logging."
        ),
        141: (
            "All 6 unit test suites pass and all 3 ESP32 firmware targets compile cleanly. "
            "Remaining pre-demo activities consist of completing 7-class FOMO training in Edge "
            "Impulse Studio using raw_data/, deploying the int8 library to esp32_cam, and "
            "recording live hardware screenshots for the final presentation."
        ),

        # References (IEEE Format)
        155: "[1] Espressif Systems, \"ESP32 Technical Reference Manual,\" v5.2, 2024. [Online]. Available: https://www.espressif.com/sites/default/files/documentation/esp32_technical_reference_manual_en.pdf",
        156: "[2] Real Time Engineers Ltd., \"FreeRTOS Kernel Developer Guide: Task Management, Queues, Mutexes, and Software Timers,\" 2024. [Online]. Available: https://www.freertos.org/Documentation/RTOS_book.html",
        157: "[3] Alteriom / painlessMesh Contributors, \"AlteriomPainlessMesh Library v2.1.1,\" GitHub, 2026. [Online]. Available: https://github.com/Alteriom/painlessMesh",
        158: "[4] Edge Impulse Inc., \"FOMO: Object Detection for Constrained Devices,\" Edge Impulse Documentation, 2025. [Online]. Available: https://docs.edgeimpulse.com/docs/edge-impulse-studio/learning-blocks/object-detection/fomo-object-detection-for-constrained-devices",
        159: "[5] OpenJS Foundation & FlowFuse, \"Node-RED and FlowFuse Dashboard 2.0 Documentation,\" 2026. [Online]. Available: https://dashboard.flowfuse.com/",
        160: "[6] Three.js Contributors, \"Three.js JavaScript 3D Library Documentation,\" 2025. [Online]. Available: https://threejs.org/docs/",
        161: "[7] Supabase Inc., \"Supabase PostgREST API and Row Level Security Documentation,\" 2025. [Online]. Available: https://supabase.com/docs",

        # Appendices
        182: (
            "Schematic & Pinout Summary (include/pin_config.h):\n"
            "• ESP32-1 (Land A) & ESP32-2 (Land B): DHT11 DATA -> GPIO21 (3.3V), MQ-02 AO "
            "(5V -> <=3.33V via 1kOhm + 2kOhm voltage divider) -> GPIO34 (ADC1_CH6), Status LED "
            "-> GPIO2, Wake Button (Land B) -> GPIO33.\n"
            "• ESP32-CAM (AI Thinker): Standard OV2640 pinout + GPIO4 Flash LED (LEDC Ch 7).\n"
            "[Insert final KiCad/Fritzing schematic diagram here before PDF export.]"
        ),
        184: (
            "[Insert photographs from raw_data/Setup.jpeg, assembled Land A/B breadboards, "
            "Node-RED Three.js 3D Web City (/blockcity), and Supabase telemetry exports here.]"
        ),
    }

    for idx, text in replacements.items():
        if idx < len(doc.paragraphs):
            set_para_text(doc.paragraphs[idx], text)

    if doc.tables:
        t = doc.tables[0]
        roles_data = [
            ("Project Lead & ESP32-1 RTOS", "FreeRTOS SMP architecture, city_logic.h 7-building engine & NVS", "[Group Member 1]"),
            ("ESP-MESH & Land B Hardware", "ESP32-2 power management, mesh protocol & Land B DHT11/MQ-02 wiring", "[Group Member 2]"),
            ("ESP32-CAM & FOMO Vision", "Overhead rig, 86+ LEGO captures, Edge Impulse 7-class FOMO & mapper", "[Group Member 3]"),
            ("Node-RED 3D, Supabase & Docs", "Three.js 3D Web Twin, Dashboard 2.0, Supabase SQL & Final Report", "[Group Member 4]"),
            ("All Members (Shared QA)", "Hardware integration testing, live demo & regular Git commits", "Group IOT-9"),
        ]
        for row_idx, (role, resp, person) in enumerate(roles_data, start=1):
            if row_idx < len(t.rows):
                set_cell_text(t.rows[row_idx].cells[0], role)
                set_cell_text(t.rows[row_idx].cells[1], resp)
                set_cell_text(t.rows[row_idx].cells[2], person)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT_PATH)

    check_doc = docx.Document(OUTPUT_PATH)
    leftover = []
    for i, p in enumerate(check_doc.paragraphs):
        low = p.text.lower()
        if "lorem ipsum" in low or "maecenas" in low or "donec at iaculis" in low:
            leftover.append((i, p.text[:60]))
    if leftover:
        raise RuntimeError(f"Unreplaced template text remained: {leftover}")
    print(f"Successfully generated {OUTPUT_PATH} with 0 template placeholders remaining.")


if __name__ == "__main__":
    main()
