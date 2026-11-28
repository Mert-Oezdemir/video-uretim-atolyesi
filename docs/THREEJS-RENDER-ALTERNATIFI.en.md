# Three.js browser rendering alternative

Date: 2026-11-28 · Status: proposal/backlog; integration and performance tests have not been performed.

[Turkish version](THREEJS-RENDER-ALTERNATIFI.md)

Inspiration: use Three.js in video editing engines and investigate a lighter path when Blender is too resource-intensive. Three.js is not faster for every scene; Blender should remain an option for photorealistic work and complex modeling/lighting.

## Compatibility with the existing architecture

Preserve the Python/FFmpeg core, approved edit plan, and separate source/final files. Add optional browser scenes without changing HyperFrames graphics or the [Blender/Higgsfield integration](../integrations/blender-higgsfield/README.md). [Video Edit Workbench](https://github.com/Mert-Oezdemir/video-edit-workbench) already documents a GSAP/Three.js scene approach: validate its render first, then hand off the resulting MP4 or image sequence as files instead of duplicating a second engine.

## Proposed workflow

1. P0: Produce HTML/Canvas, Three.js, and, where appropriate, Blender demo outputs for the same short scene. Record local environment, version, GPU/CPU, FPS, resolution, render time, memory, and output quality; make no speed claims until results are available.
2. P1: Design a handoff manifest (schemaVersion, renderer, fps, width, height, durationFrames, assetPaths, outputPath, alpha, sourceDigest, reviewStatus). Inspect compatibility with the actual files in the current job structure; these fields are proposals.
3. P1: Validate an approved local MP4 or PNG sequence with ffprobe and duration checks; test an alpha-preserving format if needed. Keep audio and captions on the existing timebase during compositing. Do not alter source files or the previous final.
4. P2: Use Flowboard Studio and Prompt Motion Studio file outputs for explanatory diagrams and 3D templates. Rendering selection rule: HyperFrames/Canvas for 2D text/cards, Three.js for interactive 3D, Blender for photorealism. Each is optional; paid services remain disabled.
5. P2: Add browser/Node/WebGL checks to doctor only when genuinely required; validate installation and MCP connectivity separately.

## Acceptance criteria

- [ ] Existing demos and acceptance checks do not regress.
- [ ] Add a three-second external scene to an approved edit; measure duration, dimensions, FPS, and audio/caption synchronization.
- [ ] Missing files or manifest mismatches produce clear errors; preserve existing media.
- [ ] Hardware/performance comparison is reproducible; cloud services and paid APIs are not required.
- [ ] Submit the preview for human approval; no automatic publishing.

First MVP: safely hand off one validated local render from Workbench. Add dependencies only when a real need has been measured.
