---
name: creative-technique-atlas
description: Select and combine art styles, animation, cinematography, editing and sound techniques for audiovisual scene planning using the local atlas.
---

# Creative Technique Atlas

Use this skill for illustration, animated storytelling, film, Shorts, scene design, camera planning, editing and audio.

1. Load the sibling catalog.json and the category list; query only relevant entries, do not stuff the full catalog into every prompt.
2. Identify intended narrative beat and emotion, target medium and duration. Emotional mappings are creative hypotheses, not facts.
3. Distinguish style, medium, line/texture, character shape, color, lighting, framing, angle, lens, motion, editing, music and sound. Prefer a coherent small set over incompatible buzzwords.
4. Build a scene matching scene.schema.json. Use exact catalog IDs; do not invent IDs. Explain why each chosen technique serves the beat.
5. Look up reference_source_ids and reference_links. Search links are discovery aids, not verified direct evidence. Match direct examples in reference-assets.json when available. Do not download, republish, or condition a model on assets without verifying use rights.
6. Run node cli.mjs compile path/to/scene.json or import compile(catalog,scene). Treat resulting text as model-agnostic planning, not as executable settings.
7. Check tool capabilities, map parameters with a verified adapter, and keep image, motion, audio, edit and deliverable stages separate. Do not claim generated media until actual rendering succeeds.
8. Preserve character identity, wardrobe, prop positions, camera direction, color script and audio continuity across shots. Reuse a locked style guide.
9. Validate the plan and test results, flag gaps, and distinguish observed results from inferred creative effects.
10. When extending the catalog, keep stable IDs, record evidence and review state, and rerun tests. Never claim exhaustive coverage.

See README.md, REFERENCES.md and examples/scenes.json for usage.
