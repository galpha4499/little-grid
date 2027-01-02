# v47 campaign UI guardrails

Baseline: exact v46 commit 0da4a73, index blob 8b855d74eb7669d445a6297ec209347108d293da.

Reproduced: title Close immediately reopened the same modal; locked introduction showed action dock/stat/resource/mission controls despite blocked action; protected River village Raze could remove the building and trigger immediate defeat; Help described mouse drag ambiguously and omitted rebuilding acknowledgment.

Patch protects mandatory story structures only, validates exact current friendly target and open explicit confirmation at Raze, retains confirmed ordinary/sandbox Raze. Title no fake close before an active campaign. During the three frozen opening cards, stocks and minimap remain informational while action dock and stat controls are hidden and mission tip suppressed. Continue restores the existing camera, selection, time gate and active controls; no new cards or forced camera changes. Help copy explains actual touch/mouse controls and rebuild acknowledgment.

Actual source/handler DOM-stub tests at 390×844, 844×390, 960×540, and prior whole-page retry + related regressions all passed. PNGs are real native-canvas game map draws with loaded historical assets, not browser HUD screenshots. v47-native-ui-state.json records actual generated HUD text and hidden/disabled state for each frame. No shared branch edits.
