#pragma once

#include "city_logic.h"
#include "city_protocol.h"
#include <math.h>
#include <stdint.h>

// ============================================================================
// BlockCity RTOS v2 — 22x23 Baseplate Coordinate Mapper & Object Deduplicator
// Top Half:    Land A (gx: 0..21, gy: 0..11)
// Bottom Half: Land B (gx: 0..21, gy: 12..22)
// ============================================================================

struct BoardRect {
    float minX;
    float maxX;
    float minY;
    float maxY;
};

// Calibrated normalized camera crop of the full 22x23 LEGO baseplate
static constexpr BoardRect DEFAULT_BOARD_RECT = {0.02f, 0.98f, 0.02f, 0.98f};

inline bool mapNormToGrid(float cxNorm, float cyNorm, uint8_t& outGx, uint8_t& outGy,
                          const BoardRect& rect = DEFAULT_BOARD_RECT) {
    if (cxNorm < rect.minX || cxNorm > rect.maxX ||
        cyNorm < rect.minY || cyNorm > rect.maxY) {
        return false;
    }
    float nx = (cxNorm - rect.minX) / (rect.maxX - rect.minX);
    float ny = (cyNorm - rect.minY) / (rect.maxY - rect.minY);
    int gx = static_cast<int>(floorf(nx * GRID_COLS));
    int gy = static_cast<int>(floorf(ny * GRID_ROWS));
    if (gx < 0) gx = 0;
    if (gx >= GRID_COLS) gx = GRID_COLS - 1;
    if (gy < 0) gy = 0;
    if (gy >= GRID_ROWS) gy = GRID_ROWS - 1;
    outGx = static_cast<uint8_t>(gx);
    outGy = static_cast<uint8_t>(gy);
    return true;
}

inline bool isLandBCoord(uint8_t gy) {
    return gy > LAND_A_MAX_ROW;
}

// Deduplicates multiple FOMO centroids belonging to the same physical brick
inline int deduplicateDetections(const VisionDetection* raw, int rawCount,
                                 VisionDetection* out, int maxOut) {
    int outCount = 0;
    for (int i = 0; i < rawCount && outCount < maxOut; ++i) {
        if (raw[i].type == BLDG_NONE) continue;
        bool merged = false;
        for (int j = 0; j < outCount; ++j) {
            if (out[j].type != raw[i].type) continue;
            int dx = abs(static_cast<int>(out[j].gx) - static_cast<int>(raw[i].gx));
            int dy = abs(static_cast<int>(out[j].gy) - static_cast<int>(raw[i].gy));
            if (dx <= MATCH_TOLERANCE && dy <= MATCH_TOLERANCE) {
                if (raw[i].conf > out[j].conf) {
                    out[j] = raw[i];
                }
                merged = true;
                break;
            }
        }
        if (!merged) {
            out[outCount++] = raw[i];
        }
    }
    return outCount;
}
