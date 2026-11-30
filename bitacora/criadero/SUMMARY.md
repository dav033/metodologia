# criadero — Summary

_Rewritten (not appended) whenever the state changes. Keep it under ~60 lines._

## Purpose
A playful 3D artificial/natural selection sandbox for the owner: creatures with heritable speed, vision and perception live, eat, breed and die.
Last confirmed with owner: 2026-11-28

## Current state
`~/dev/criadero` (Vite + TS + three.js, local repo, dev server 127.0.0.1:5280). Four biomes (meadow, hills, desert, tundra) with lakes, tree groves, oases; seasons and world events; herbivores and predators with Mendelian traits, ~30 mutation genes (tail, claws, fur, fat, gigantism, fangs, hide, tusks, spines, neck, swimmer, brain/culture, pack, aggression…), learning and culture, diet niches, assortative mating and named species; recolonisation of empty zones; 📈 selection panel (trait histories, selection differentials), 🧬 species, 🧠 culture, ⚡ events, 📜 log. Instanced rendering with LOD; simulation ~1.5–3 ms/step.

## Active focus
- Make true natural selection visible; balance predators in the desert (70 % presence).

## Top pending (see PENDING.md)
- P-002 live sliders

## Recent decisions (see DECISIONS.md)
- D-001 3D MVP pivot · D-002 per-species config

## Known issues
- Predator persistence relies on immigration (D-004); predator mutations evolve weakly (small population).

_Last updated: 2026-11-28_
