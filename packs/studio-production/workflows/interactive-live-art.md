# Interactive art, TouchDesigner and live visuals

1. Brief: audience experience, interaction, venue, duration, inputs/sensors, outputs, latency, reliability, accessibility and fail state.
2. System plan: signal/data flow, node graph, control mapping, media playback, routing, protocols, resource budget and fallback.
3. Prototype one critical interaction and the complete output path early.
4. Build modular networks with meaningful names, documented parameters, versioned files and reproducible dependencies.
5. Test target resolution/refresh, frame rate, latency, dropped frames, CPU/GPU/memory, startup/recovery, disconnects, audio sync and long-run stability.
6. Create startup/shutdown instructions, operator controls, safe default, offline mode, spare media and recovery runbook.
7. Test actual output chain where possible: display/projector, mapping, scaling, colour, sound, interaction range, accessibility.
8. Deliver project, media/dependency manifest, hardware/software requirements, setup diagram, operator guide and tested fallback.
Graceful degradation and recovery are quality requirements. Do not describe a live build as production-ready without testing on representative target conditions.
