# Changelog — FS25 Realistic Soil & Fertilizer REFINED

## 3.0.0.0 (REFINED edition)

Fork of FS25_SoilFertilizer v2.4.6.0 focused on Precision-Farming-quality soil maps.

### Per-pixel soil value maps (new core)

- New `SoilValueMaps` module: one runtime engine bit-vector map per layer
  (Nitrogen, Phosphorus, Potassium, pH, Organic Matter, Compaction) at
  `terrainSize / 2` resolution — ~2 m/pixel on standard maps, the same
  resolution class as Precision Farming. Created at runtime with
  `createBitVectorMap` + `loadBitVectorMapNew`, so it works on **every** map
  with no GRLE authoring or map preparation.
- Maps persist to the savegame folder (`sfSoilMap_*.grle`) via
  `saveBitVectorMapToFile` / `loadBitVectorMapFromFile`.
- Fresh fields are seeded with the regional field averages plus
  Perlin-noise within-field variation, so a new save looks like a real PF
  soil map instead of flat colour blocks.
- Existing savegames migrate automatically: legacy 10 m `zoneData` cells are
  transferred into the new maps on first load (no progress lost).
- Five additional per-pixel display layers: **weed pressure, pest pressure,
  disease pressure, field urgency and yield efficiency**. These are
  live-mirrored from the field-level simulation (round-robin sweep, uniform
  whole-field shifts that preserve local detail), so every PDA layer now
  renders through the same crisp engine pipeline. Sprayed strips (See & Spray
  pest/disease reduction) and strip-till lanes write locally into the
  pressure maps. Layer files are gated per-layer on load, so saves made with
  the six-layer version seed only the new layers and keep their existing
  pixel data.

### Per-pixel write paths

- Sprayers/spreaders paint continuous boom-width strips
  (`setParallelogramWorldCoords`) into the value maps instead of stamping
  10 m cells.
- Harvest depletion, rain leaching, daily drift (fallow recovery, pH drift,
  OM decay) and compaction decay apply as whole-field polygon shifts that
  preserve within-field variation; sub-step deltas accumulate so slow drifts
  are never lost to 8-bit quantisation.
- Tillage residue incorporation, compaction and subsoiler relief write
  locally at the tool position.
- Variable Rate sections, See & Spray nutrient adequacy, HUD/tooltip
  readouts and `getFieldInfo` all sample the per-pixel maps first, with
  field averages as fallback.

### PF-style rendering

- PDA soil map now renders through the engine density-map visualization
  pipeline (`createDensityMapVisualizationOverlay`), the same pipeline PF and
  the vanilla growth overlay use: crisp per-pixel colouring, 16 quantized
  colour classes, no point budget, no Lua draw cost. All 11 layers render
  per-pixel; the legacy dot renderer remains as fallback for older engines.
- Minimap heatmap backed by the same runtime maps.
- Legend switched to PF-style discrete colour classes with the layer's real
  value range (e.g. pH 5.0 → 7.5).

### Multiplayer

- Value maps stream to joining clients as RLE-compressed chunks of a coarse
  sync grid after the regular field sync (own drip-fed dispatcher, dedicated
  server safe).
- Periodic per-layer checksums (every 5 minutes) let clients detect drift
  and request an automatic layer resync.

### Tooling

- New console commands: `SoilVmStats`, `SoilVmRead [x z]`,
  `SoilVmPaint <layer> <value> [radius] [x z]`, `SoilVmReseed`.
- `SoilRerollFields` / `SoilRerollUnownedFields` now repaint the value maps.

### Compatibility

- Precision Farming stand-down behaviour unchanged: when PF is active the
  mod disables itself entirely.
- Legacy `zoneData` retained for weed/pest/disease pressure and See & Spray
  cell checks; nutrient values now live exclusively in the value maps.
