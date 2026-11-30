# criadero — Decision log

_Append-only. Newest at the bottom. Never delete or rewrite an entry: when a decision changes, add a new one
with `Supersedes: D-xxx` and edit only the old entry's `Status` line to `Superseded by D-yyy`._

<!-- Entry format:
## D-001 — <short title>
- **Date:** YYYY-MM-DD · **Status:** Accepted | Superseded by D-xxx | Reverted
- **Context:** why this came up
- **Decision:** what we chose
- **Alternatives:** option — why rejected
- **Consequences:** + good / − cost or risk
- **Source:** [day log](YYYY-MM/Wn/YYYY-MM-DD.md) · REQ-xxx (if any)
-->

## D-001 — Pivot REQ-001 to a 3D ecosystem MVP
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner replaced the planned 2D breeding game with "an absolute MVP": 3D world, herbivores with energy, speed, vision, perception, food, 30-year life; no tests, fast iteration.
- **Decision:** three.js + Vite + TS, pure `sim.ts` separate from `main.ts`; vision = sight distance, perception = field-of-view angle; cost ∝ speed², vision and FOV; 1 year = 2 s; headless node scripts in the scratchpad instead of tests.
- **Alternatives:** keep the approved 2D plan — owner overrode it.
- **Consequences:** + quick visible results; − no regression tests.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-002 — Predators with per-species configuration
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner asked for 2 predators alongside 10 herbivores.
- **Decision:** one `Animal` type with `species`; per-species config (fertility, metabolism, satiety, mate call range, catch chance, smell); herbivores flee visible predators first; founders get staggered ages.
- **Alternatives:** separate predator class — duplicates movement/breeding.
- **Consequences:** + easy tuning; − coexistence not yet stable (P-001).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-003 — Perception is a predator-detection trait
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner expects perception to fall without predators; it rose because a wide FOV also found more food.
- **Decision:** herbivores search food within min(perception, 60°); perception energy cost raised 5×.
- **Alternatives:** only raise the cost — wide FOV would still pay off via food.
- **Consequences:** + perception declines without predators (600 y, 4/4 seeds); − selection with predators is weak and noisy.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-004 — Open ecosystem with immigration
- **Date:** 2026-11-28 · **Status:** Superseded by D-008
- **Context:** owner asked for less food; with less food the predator population is small and goes extinct by chance.
- **Decision:** when a species has fewer than 2 living members, an adult female+male pair with fresh founder genes arrives from the edge, at most every `immigrationYears` (15). Food 8/s, predator cap 8.
- **Alternatives:** keep food 12 (weaker per-capita scarcity requested by owner); a larger world (heavier rendering).
- **Consequences:** + predators always present, less food; − immigrants inject fresh genes, diluting selection slightly; counted in the HUD.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-005 — Discrete diploid mutations ("rasgos")
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants mutations that can later lead to new species: tail, far vision, claws.
- **Decision:** separate `mutations.ts` registry; each mutation is a diploid gene (0 = wild type) inherited Mendelian-style, appearing/reverting by mutation; phenotype = additive mean or dominant presence; effects and upkeep in one `EFFECTS` table. Predator catch = 45 % + 15 % per 5 cm claws (max 95 %).
- **Alternatives:** more continuous traits — would not give discrete markers to split species later.
- **Consequences:** + new mutations are one registry entry; − predator population (cap 8) is small, so their mutations mostly drift.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-006 — Larger predator population so selection beats drift
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** with cap 8 predator mutations drifted and immigrants reset their genes; owner saw predators "only eat".
- **Decision:** predator cap 20, food 12/s (partially reverts the food cut of D-004; immigration stays as a safety net).
- **Alternatives:** stronger claw effect or immigrants with current genes — do not fix drift itself.
- **Consequences:** + predators fix tail/claws/far vision, arms race in speed; − more food means less per-capita scarcity requested earlier, more animals on screen.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-007 — Body weight trait
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants weight to slow animals and protect heavy herbivores, with claws as the counter.
- **Decision:** continuous inherited `weight` (kg) in `Traits`; effects in `weight.ts` (speed exponent 0.4, upkeep per kg, prey weight limit 100 kg + 10 kg per claw cm).
- **Alternatives:** weight as a discrete mutation — owner described a continuous scale.
- **Consequences:** + new defence/attack axis; − early runs favour light fast herbivores, not giants.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-008 — Closed ecosystem
- **Date:** 2026-11-28 · **Status:** Accepted · Supersedes the immigration part of D-004
- **Context:** owner wants a closed world; with predator cap 20 runs already needed 0 immigrants.
- **Decision:** `immigrationYears: 0` by default (code kept, disabled).
- **Consequences:** + genes only change through inheritance and selection; − a species can go extinct for good.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-009 — Weight arms race: gigantism, fat, catch from 45 kg, 15 % mutation
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner saw weights stuck near 45 kg; blending inheritance erodes variance and fat was rarely stored.
- **Decision:** `gigantism` gene (×1.4 / ×1.8 lean weight), stronger accumulation (from 50 % energy, 70 % of meal, up to 2× weight), catch difficulty from 45 kg, heavier predators stronger, mutation 15 %, closed-system tuning c11 (food 14).
- **Consequences:** + 8/8 seeds coexist 300 y; herbivores ~46–61 kg (up to 116), predators 54–88 kg with claws; − higher mutation adds noise to every trait.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-010 — Two sealed biome sections
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants relief: a meadow with hiding grass and a hilly zone, sealed from each other.
- **Decision:** two 100×100 sections side by side, each a full copy of the tuned ecosystem (same initial counts and food rate), separated by a wall; grass blocks sight unless the observer is also in grass; slopes slow and cost energy scaled by body weight.
- **Alternatives:** split the old 100×100 world in half — would halve each population and break the tuned stability.
- **Consequences:** + two parallel experiments to compare; − twice the animals to simulate and draw.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-011 — Leaky wall between sections
- **Date:** 2026-11-28 · **Status:** Accepted · Amends D-010
- **Context:** owner wants occasional migration between meadow and hills.
- **Decision:** each time an animal hits the inner wall it crosses with 20 % probability (`wallCrossChance`) and joins the other section; the outer edges stay closed.
- **Consequences:** + gene flow and recolonisation between zones; − the zones are no longer fully independent experiments.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-012 — Quadratic claw benefit
- **Date:** 2026-11-28 · **Status:** Accepted · Amends D-005/D-009
- **Context:** owner: small claws should barely matter, long claws should change the hunt.
- **Decision:** catch bonus 0.15 × (cm/5)², prey weight limit + 4 × cm² kg; predator weight strength halved to 0.75 kg prey per kg so claws weigh more.
- **Consequences:** + strong payoff for long claws; − selection must cross a flat start before claws pay.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-013 — Ferns: a rich food niche for big herbivores
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** herbivores converge on a small, fast, fast-breeding "rodent" strategy, so size and claws never pay.
- **Decision:** a second food kind (fern) worth 3× a plant plus direct fat, that must be chewed in place for 3 s × (60/kg)²; light herbivores skip it.
- **Alternatives:** bigger bites for heavy animals, active defence — owner chose a food niche.
- **Consequences:** + size gets its own payoff, chewing exposes animals to predators; − more tuning surface.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-014 — Four biomes, gaits and day/night
- **Date:** 2026-11-28 · **Status:** Accepted · Extends D-010/D-011
- **Context:** owner wants calmer visuals, two more zones, smarter behavior, day/night and a small walking cost.
- **Decision:** 2×2 world (meadow, hills, desert heat + oases, tundra cold with fat/size insulation); energy = basal + running cost × gait²; rest/walk/run gaits; herbivores sleep at night; night sight ×0.55. Slower default playback (½x) with smoothed drawing instead of a longer simulated year (keeps the tuned balance).
- **Alternatives:** longer `secondsPerYear` — would retune every rate.
- **Consequences:** + four parallel experiments with opposite pressures on size/fat (Bergmann-like); − behavior change shifted balance, needs revalidation.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-015 — Mendelian polygenic continuous traits
- **Date:** 2026-11-28 · **Status:** Accepted · Supersedes blending inheritance (traits.ts midpoint + mutation)
- **Context:** owner found variability very hard to keep; blending halves variance each generation (Jenkin's objection to Darwin).
- **Decision:** speed, vision, perception and weight each come from 4 diploid loci, additive on a log scale; one random copy per locus from each parent; 5 % per-copy mutation.
- **Consequences:** + siblings differ, population variance persists so selection has material; − every earlier balance tuned under blending needs revalidation.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-016 — Prey-limited predator breeding
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** with sleeping prey and Mendelian variance predators overshot and wiped all herbivores.
- **Decision:** a predator can breed only while its zone has at most one predator per 5 herbivores (`preyPerPredator`), besides the fixed cap; climate and climbing costs scale with species metabolism.
- **Consequences:** + herbivores no longer collapse; − predators in harsh zones can age out when prey is scarce (P-006).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-017 — Fur, skin fat, coat colour camouflage, snow grip
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants cold adaptations (fur, insulating fat), claws as snow grip, fur as protection and camouflage by coat colour.
- **Decision:** `fur` and `skinFat` mutations; fat insulation exp(-k·fat/lean) with k boosted by skin fat; fur trades cold relief for desert heat; heritable RGB coat whose match with the biome ground shortens the distance at which others notice the animal (stronger with fur); claws on both species with snow grip.
- **Consequences:** + opposing pressures per biome (white furry fat tundra vs sand-coloured lean desert); − more traits to balance and draw.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-018 — Performance: spatial grid, pruning, staggered perception, render LOD
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner found the simulation too expensive; 10x needed 3.4 s of compute per real second.
- **Decision:** grid queries per section, dead animals pruned into tallies, perception every 4 steps staggered by id (contact checks every step); rendering: full models near the camera at normal speed, instanced crowd far away and for everyone at ≥10x with lower pixel ratio.
- **Consequences:** + 8× faster simulation; − decisions lag up to 4 steps (~0.13 s simulated), balance revalidated.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-019 — Low gene flow between biomes; real desert cost of coats
- **Date:** 2026-11-28 · **Status:** Accepted · Amends D-011 (20 % → 2 %), D-017
- **Context:** all four biomes converged on one herbivore type; fur and skin fat were near-universal even in the desert.
- **Decision:** wall crossing 2 % per hit (allopatric divergence); desert heat × (1 + 2.5·fur + 1.0·skinFat + fat terms).
- **Consequences:** + biomes can evolve their own types; − weaker rescue of extinct local populations.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-020 — Individual learning with cultural inheritance
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants small-scale events (being chased, escaping into grass) to teach animals, and the lessons to pass to their offspring.
- **Decision:** per-animal contextual bandit over 16 situations × 4 strategies for escape, forage and hunt; rewards from outcomes; newborns inherit a blend of both parents' values (cultural, not genetic — Lamarckism does not work through genes); juveniles copy their mother; learning ability and cultural fidelity are heritable genes with energy cost; biography per animal, world log and notable toasts.
- **Alternatives:** fixed lessons only (simpler, less emergent); neural nets per animal (costly, opaque).
- **Consequences:** + emergent biome cultures and Baldwin-like effects; − more state per animal, balance shifts.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-021 — Roaming predators
- **Date:** 2026-11-28 · **Status:** Accepted · Amends D-019
- **Context:** zone predator populations of 5–9 die of old age without breeding (desynchronised readiness, sex imbalance); parameter tweaks swing between extinction and prey collapse.
- **Decision:** predators cross walls at 25 % (herbivores stay 2 %), and do not seek mates while their zone has no room to breed.
- **Consequences:** + zones are recolonised (presence 100/86/49/54 %); − predator genes and culture mix across biomes.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-022 — Predator ecology for harsh biomes
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** desert and tundra predators could not hold on; owner approved every brainstormed idea.
- **Decision:** thirst and oasis drinking, day-only desert heat with a night-vision gene, carrion, critters, pack hunting gene with shared kills, deep-snow weight penalty, omnivore, torpor and homebody genes; food rendered with instanced meshes.
- **Consequences:** + several independent routes for predators to persist and specialise per biome; − many new parameters to balance.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-023 — Biome-specific herbivore advantages and aggression
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** herbivores converged on the same fast type in every biome and rarely passed 100 kg.
- **Decision:** tundra digging (claws), desert water-saver gene, grass hides scent in the meadow; aggression gene where heavy herbivores stand their ground and repel bites with odds growing with their weight ratio over the predator.
- **Consequences:** + a defensive 'buffalo' strategy that rewards size; − aggressive light animals die confronting.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-024 — Fluctuating environment: seasons and world events
- **Date:** 2026-11-28 · **Status:** Accepted · Closes the idea in P-008
- **Context:** owner goal: mechanisms that force real diversity and make selection visible; a constant world settles on one optimum.
- **Decision:** per-biome seasonal cycles (strong tundra winter, desert dry season) and rare random or owner-triggered events (drought, harsh winter, wildfire, frequency-dependent epidemic, bloom, land bridge).
- **Consequences:** + fat finally pays in the tundra, rare phenotypes favoured by epidemics; − more population swings, some zones dip low in winter.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-025 — Jarman–Bell: big guts make giants viable
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** herbivores rarely passed 100 kg; penalties above 100 kg were steeper than any benefit.
- **Decision:** plant and fern energy × (lean kg / 40)^0.35 (cap ×1.8); heavy threshold 130 kg, speed exponent 1.0, heavy upkeep 0.02/kg.
- **Consequences:** + herbivores 15–54 % over 100 kg, up to 244 kg, predators unaffected (100 % presence); − bigger animals compete harder for plants.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-026 — Fat for every animal; predator recolonisation
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** fat stayed at ~1.5 % body weight (only gene carriers stored it; satiety bug stopped big herbivores at 50 % energy); zones losing predators stayed empty.
- **Decision:** every animal stores fat above 50 % energy (cap 15 % lean, up to 50 % with accumulation), burn below 25 %; herbivore satiety relative to capacity; empty zones attract two predator pairs from a neighbour after 25 years.
- **Consequences:** + reserves can matter (winters, droughts), zones get recolonised; − fatter animals are slower and heavier.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-027 — Arms race and landscape niches
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner goal: fangs, skin toughness, water bodies, vegetation/trees to force diversity.
- **Decision:** unified combat (`combat.ts`) with fangs vs hide armour, tusks and spines; lakes (swimmer refuge), tree groves (cover, sight blocked) with browse for long necks.
- **Consequences:** + new niches (browser, swimmer, armoured, tusked); − predation is too rare (~8 % of herbivore deaths) for defence traits to be strongly selected — needs a predation-pressure pass.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-028 — Diversity-maintaining mechanisms and named species
- **Date:** 2026-11-28 · **Status:** Accepted · Closes P-003
- **Context:** one herbivore type per biome; owner wants true diversity and speciation to be visible.
- **Decision:** frequency-dependent predation (search image), diet niches with competition, assortative mating with a hybrid penalty, lineage tracking that names a species after sustained reproductive isolation; history/selection panel to show it.
- **Consequences:** + coexisting types and occasional named species; − speciation is rare at current scales, predators remain the fragile link.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-029 — Real costs of size (no single weight meta)
- **Date:** 2026-11-28 · **Status:** Accepted · Balances D-025
- **Context:** owner saw weight become the meta: size had perks and almost no cost below 130 kg.
- **Decision:** agility (turning ∝ √(40/kg), zigzag escapes, dodge ratio on strikes), tall grass hides only < 70 kg bodies, Kleiber basal metabolism (kg/40)^0.75.
- **Consequences:** + small agile hiders and large armoured grazers coexist (weight SD 16–30 kg), predators steadier (desert 84 %); − tuning of size-related numbers is now coupled.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-030 — Owner-controlled borders
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wants to lift the walls between biomes at will.
- **Decision:** `world.bordersOpen` toggle: walls hidden, crossing always succeeds, grid perception and mate search ignore the zone filter; announced in the log.
- **Consequences:** + experiments: isolate (allopatric divergence) then reconnect to test reproductive isolation; − open borders homogenise biomes.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-031 — No artificial population cap
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** a fixed cap (150 herbivores, 20 predators per zone) blocked breeding when full, weakening selection and favouring drift.
- **Decision:** safety caps 400/100 per zone (adjustable), real limits from food, climate, predation and the predator prey rule.
- **Consequences:** + natural boom-bust dynamics, stronger selection, larger populations for speciation; − up to ~1000 animals to simulate/draw (still ~2.5 ms/step).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-032 — Herd defence
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** aggression was rarely used (prey lighter than predators) and did not couple with weight.
- **Decision:** aggressive neighbours make a herbivore bolder and the defence stronger (threshold −20 %/ally, +35 % repel/ally, extra mass ratio).
- **Consequences:** + group defence emerges (musk-ox ring, buffalo mobbing); − predators a little less dominant in tundra.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-033 — Anatomical reproductive isolation
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner: very different animals (75 vs 230 kg) should not breed; the hybrid penalty only bit in crowded zones.
- **Decision:** fertility = size compatibility (1 up to 1.5× weight ratio, 0 at 3×) × (1 − 0.3 × genetic hybrid penalty); no courting below 15 % compatibility.
- **Consequences:** + real barrier once populations diverge; − alone it produced no species in 400 y because biomes diverge < 1.6× in weight (needs neutral incompatibilities, P-016).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-034 — Allopatric speciation via pool divergence clock
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner expected different species across biomes; only sympatric splits were detected and real divergence time is far beyond the sandbox.
- **Decision:** compressed Dobzhansky–Muller clock between zone gene pools (free < 120 y, sterile at 320 y, −6 y per born cross-pool litter); fully incompatible resident pool → new species named after its biome.
- **Consequences:** + 2–4 species per 500 y, isolation survives open borders, panel shows inter-biome fertility; − divergence is a clock, not real loci.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-035 — Breeding cost scales with mass^0.75
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** gigantism rose in every biome; capacity ∝ weight but breeding cost was absolute.
- **Decision:** breed threshold and cost × (lean/40)^0.75 (Kleiber).
- **Consequences:** + size optimum differs by biome (30–100 kg); − predators weaker in some seeds (P-017).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-036 — Predators exempt from size-scaled breeding; prey 170; herd repel 0.2
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner: predators being crushed; ablation pinned the Kleiber breeding cost (52 → 90 without it).
- **Decision:** Kleiber scaling only for herbivores; preyEnergy 150 → 170; herd repel bonus 0.35 → 0.2 per ally.
- **Consequences:** + mean predators ~88 (70–130) in 4 seeds × 400 y; − size of predators is no longer checked by breeding cost.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-037 — Populations 4× smaller; rescue immigration
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner wanted 8× smaller populations with the same behaviour. Per-animal intake depends on standing food density, so regrowth was cut while standing caps were kept. At ÷8 predators (3–10 per zone) died out in 12/12 runs; owner chose ÷4.
- **Decision:** regrowth ÷4 (plants, ferns, leaves, critters), caps 100/25, founders 20/5, full fields at start, predator smell 10 m and breedEnergy 40, scaled thresholds, and rescue immigration (2+2 founders from beyond the map after 25 y with no neighbour source).
- **Consequences:** + ~4× fewer animals and faster steps, herbivore dynamics preserved, species still form; − predators present ~50 % of the time per zone with extinction/return cycles (was ~90 %).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-038 — Predator prey rule 1:2 and faster return
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** after D-037 predators were fed but the 1-per-5-prey rule blocked ~70 % of breeding; they died out by chance.
- **Decision:** preyPerPredator 5 → 2, predator safety cap = half herbivore cap, predator recolonisation after 10 y, rescue after 15 y.
- **Consequences:** + presence ~67 % per zone, mean 26 alive; − desert still often without predators; stronger predation pressure.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-039 — Biome powers
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner designed four biome powers awakened by eating animals of a biome.
- **Decision:** Adivino (desert), Guerrero (tundra), Cazador (meadow), Insomne (hills); awakened after eating > 6 animals of one biome (owner said 15, unreachable: predators eat 2–9 in a life); individual, one per animal, moderate strength, longevity ×1.5, upkeep ×0.75; auras and panel counts.
- **Consequences:** + rare heroic predators, visible; predator presence unchanged; − herbivores cannot awaken powers until they eat animals; threshold differs from the owner's number.
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-040 — Legends duel and ascend; no caps
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** owner: powered animals hostile to each other; two legend kills ascend; population self-regulated, no limits.
- **Decision:** duels to the death between powered predators in sight; ascension after 2 legend kills: Provocador (chooses to lure beatable rivals or prey; lured are clumsy), Payaso (agility ×1.6, flees stronger rivals), Pugilista (wounds ×0.2, upkeep ×0.7, more strength), Poeta de medianoche (invisible at night, sleep spells); ascended strike ×1.3; caps removed (supersedes the max-2 rule).
- **Consequences:** + legends stay rare through duels (~1 alive avg), dramatic events; − Pugilista/Poeta rare (need a warrior/sleepless winning 2 duels).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001

## D-041 — Legends: per-biome threshold, truce, fed duels
- **Date:** 2026-11-28 · **Status:** Accepted
- **Context:** Guerrero/Insomne rare (prey split among many predators); new legends died in 1–2 years to veterans.
- **Decision:** 7 sparks in tundra/hills (9 elsewhere), 5-year truce after awakening, duels only when both > 50 % energy.
- **Consequences:** + all four powers appear, legends live 6–13 y median; − runs vary a lot (one power can dominate a run).
- **Source:** [day log](2026-11/W5/2026-11-28.md) · REQ-001
