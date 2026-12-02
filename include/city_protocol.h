#pragma once

#include <stdint.h>

// ============================================================================
// BlockCity RTOS v2 Shared Protocol, 7-Building Ruleset & 22x23 Grid Constants
// ============================================================================

enum BuildingType : uint8_t {
    BLDG_NONE           = 0,
    BLDG_RUMAH          = 1,
    BLDG_PLTN           = 2,
    BLDG_SUNGAI         = 3,
    BLDG_HUTAN          = 4,
    BLDG_PABRIK         = 5,
    BLDG_GEDUNG         = 6,
    BLDG_PATUNG_MERDEKA = 7,
    NUM_BUILDING_TYPES  = 8
};

enum BuildingStatus : uint8_t {
    BSTATUS_EMPTY       = 0,
    BSTATUS_ACTIVE      = 1,
    BSTATUS_ILLEGAL     = 2,
    BSTATUS_WAIT_REMOVE = 3
};

enum RandomEventType : uint8_t {
    EVT_NONE          = 0,
    EVT_FESTIVAL      = 1, // +15 Happiness
    EVT_BOOM          = 2, // +Rp 300 bonus
    EVT_HEATWAVE      = 3, // -10 Happiness, +10 Pollution
    EVT_SMOG          = 4, // +25 Pollution, -8 Happiness
    EVT_BLACKOUT      = 5, // -10 Energy reserve & -10 Happiness
    EVT_IMMIGRATION   = 6, // +8 Population (capped by maxPop)
    EVT_GREEN_SUBSIDY = 7, // +Rp 200 & -10 Pollution
    NUM_RANDOM_EVENTS = 8
};

// Baseplate Grid Dimensions (22 cols x 23 rows)
static constexpr uint8_t GRID_COLS          = 22;
static constexpr uint8_t GRID_ROWS          = 23;
static constexpr uint8_t LAND_A_MAX_ROW     = 11; // Rows 0..11 = Land A (Top)
                                                  // Rows 12..22 = Land B (Bottom)
static constexpr int     MAX_BUILDINGS      = 24;
static constexpr uint8_t MATCH_TOLERANCE    = 2;  // +/- 2 studs centroid match tolerance
static constexpr uint8_t REMOVE_MISS_FRAMES = 3;  // Consecutive missing frames before removal

// Starter & Balancing Constants (Currency: Indonesian Rupiah, Rp)
static constexpr int32_t STARTER_MONEY      = 1000;
static constexpr int16_t STARTER_POP        = 10;
static constexpr int16_t STARTER_MAX_POP    = 10;
static constexpr float   STARTER_HAPPINESS  = 70.0f;
static constexpr int32_t COST_LAND_B        = 1500;

// Building Requirements & Thresholds
static constexpr int16_t PABRIK_POP_PER_UNIT  = 10;
static constexpr int16_t PATUNG_MIN_POP       = 50;
static constexpr float   POLLUTION_MOD_THRESH = 60.0f;
static constexpr float   POLLUTION_SEV_THRESH = 100.0f;
static constexpr float   ANARCHY_HAP_THRESH   = 30.0f;

// DHT11 Climate Thresholds (Ideal: 20-32 C, 40-75% RH)
static constexpr float TEMP_IDEAL_MIN    = 20.0f;
static constexpr float TEMP_IDEAL_MAX    = 32.0f;
static constexpr float TEMP_EXTREME_MIN  = 18.0f;
static constexpr float TEMP_EXTREME_MAX  = 36.0f;
static constexpr float HUM_IDEAL_MIN     = 40.0f;
static constexpr float HUM_IDEAL_MAX     = 75.0f;
static constexpr float HUM_EXTREME_MIN   = 30.0f;
static constexpr float HUM_EXTREME_MAX   = 85.0f;

// Game Clock (1 game-hour = 60,000 ms at 1x speed; 24 hrs/day, 30 days/month)
static constexpr uint32_t BASE_GAME_HOUR_MS  = 60000;
static constexpr uint32_t SENSOR_POLL_MS     = 2500;
static constexpr uint32_t MESH_TELEMETRY_MS  = 3000;
static constexpr uint8_t  EVENT_DURATION_HRS = 4;

// ESP-MESH Command Keys
#define CMD_HELLO_EXPANSION "HELLO_EXPANSION"
#define CMD_UNLOCK_BLOCK_B  "UNLOCK_BLOCK_B"
#define CMD_LOCK_BLOCK_B    "LOCK_BLOCK_B"
#define CMD_TELEMETRY_B     "TELEMETRY_B"
#define CMD_SYNC_TIME       "SYNC_TIME"
