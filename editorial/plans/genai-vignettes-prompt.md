# GenAI Vignettes — Master Agent Prompt & Disk Style References (35 Slots)

**Created:** 2026-12-07 · **Scope:** All 35 `planned-gen` slots from [visual-encyclopedia-plan.md](visual-encyclopedia-plan.md) & [visual-sources.csv](../../research/registry/visual-sources.csv) · **Rules:** [illustration-style-guide.md](illustration-style-guide.md) & [image-generation-guide.md](image-generation-guide.md)

Use the prompt block below when handing the 35 `GEN` vignettes to an image-generation agent. Every slot names its **accepted on-disk style reference** (from `manuscript/assets/plates/` or `edit OK` files in `materials/references/`) so the agent stays visually consistent with the existing book without touching `look only` BnF scans (Rule 9).

---

## Copy-Paste Agent Prompt

```text
Generate the 35 reader-helper vignette plates (`GEN`) for *The Book of the Million* (Marco Polo reimagined), working chapter by chapter from `editorial/plans/visuals/vol-{1,2,3}/*.md`.

Before generating any plate, read:
1. `editorial/plans/illustration-style-guide.md` (regional traditions, Rules 1–12, no-script/no-seal guardrails, 300 dpi tech spec)
2. `editorial/plans/image-generation-guide.md` (prompt structure `[STYLE] [SCENE] [PERIOD] [FORMAT]` + `[AVOID]`, sidecar YAML format, filing)
3. The specific chapter visual plan (`editorial/plans/visuals/vol-N/...md`) for the slot's anchor, target filename, and historical cautions.

Hard rules for EVERY plate:
- **No legible text, calligraphy, inscriptions, red seal stamps, or signatures** anywhere in the image (leave cartouches/banners blank).
- **Use on-disk style references:** Attach the accepted project-owned hero plate (`manuscript/assets/plates/...`) and/or `edit OK` reference (`materials/references/...` per `materials/references/README.md`) listed for each slot below as **style/dress references only**—never copy their composition (Rule 5) and **never** attach `look only` BnF scans (Rule 9).
- **Recurring figures:** Whenever Marco, Niccolò, Maffeo, Kublai, or Cocachin appears, run `python3 tools/characters.py cue <id> <year>` and paste its `[PERIOD]` and `[AVOID]` lines into the prompt.
- **Format & Resolution:** sRGB PNG, minimum **918 px wide** (for `width=68%` at 300 dpi; target 1350–1536 px wide). Use `4:3` landscape or `3:4` portrait as specified (or `16:9` cropped to `2:1` for handscroll crops).
- **Filing:** Save accepted master to `manuscript/assets/plates/<slot>-<slug>.png` (matching the target path in the chapter's visual plan), save its YAML sidecar to `materials/plates/<slot>-<slug>.yaml`, and add a row to `manuscript/assets/ATTRIBUTIONS.md` § Generated plates. Every caption in the manuscript must carry Rule 1's disclosure: *"Modern illustration in the manner of [tradition]. Not a historical artifact. This edition."*

---

### Volume I (10 `GEN` slots)

1. **`I-1b`** (Ch. I-1) — *Dawn clash of Venetian and Genoese war galleys at Curzola*
   - **Tradition / Format:** Italian Gothic illumination (Venetian trecento / Paolo Veneziano manner), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-1-genoa-dictation.png` (style); `materials/references/ref_I-01_yule1903-galley-fight.jpg` (`edit OK`, galley oar-banks & crossbowmen); `materials/references/ref_I-04_cocharelli-bl-add27695-f5r-harbour-galleys-roundships.jpg` (`edit OK` outside UK, Genoese galleys)
   - **Avoid:** cannon/gunpowder, legible banners, modern ships.

2. **`I-3c`** (Ch. I-3) — *The two Dominican friars turn back at Layas under Templar escort*
   - **Tradition / Format:** Crusader Acre school (Arsenal Bible, c. 1250s manner), `3:4`
   - **Disk style refs:** `manuscript/assets/plates/I-4-layas-quay.png` (harbour setting); `materials/references/ref_I-04_cocharelli-bl-add27695-f5r-harbour-galleys-roundships.jpg` (`edit OK` outside UK, harbour & roundships)
   - **Character cues:** `python3 tools/characters.py cue marco 1271` (also `niccolo 1271`, `maffeo 1271` — no *paiza* yet).
   - **Scene:** Two Dominican friars in black-and-white habits handing sealed letters and rock-crystal vessels to the Polos on a stone quay while Templars in white mantles with red crosses stand by; pack-mules waiting.

3. **`I-5e`** (Ch. I-5) — *The one-eyed cobbler prays and the mountain moves outside Baudas*
   - **Tradition / Format:** French Gothic marvel lens (*Livre des merveilles* manner), `3:4`
   - **Disk style refs:** `manuscript/assets/plates/I-5-caliph-treasure.png` (LdM marvel-lens style); `materials/references/ref_I-02_omont1907-pl1-f1r-page.jpg` (`edit OK`, LdM composition idiom)
   - **Scene:** Humble one-eyed cobbler kneeling before a lifted processional cross and Christian townsfolk while mounted riders in Mongol/Abbasid dress watch a rocky hill heave upward.

4. **`I-6b`** (Ch. I-6) — *The Three Magi peer into the well as fire drops from heaven*
   - **Tradition / Format:** Ilkhanid Persian painting (*Jami' al-Tawarikh* manner), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-6-saba-magi-tombs.png` (same chapter's Ilkhanid style & Persian dress); `manuscript/assets/plates/I-7-carauna-escape.png`
   - **Avoid:** Safavid turbans, European Renaissance Magi crowns/robes, legible script.

5. **`I-7e`** (Ch. I-7) — *Townsfolk of Hormos wading chin-deep in palm canals during the samūm*
   - **Tradition / Format:** Ilkhanid Persian painting (*Jami' al-Tawarikh* manner), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-7-carauna-escape.png` (Ilkhanid paper ground & palette); `manuscript/assets/plates/I-6-saba-magi-tombs.png`
   - **Scene:** Merchants and locals in thin white linen submerged chin-deep in a shaded garden canal under bending date palms while ochre dust blows above. (Omit the Ramusio baked-army story.)

6. **`I-8e`** (Ch. I-8) — *The fabled Paradise Garden of the Old Man of the Mountain*
   - **Tradition / Format:** French Gothic marvel lens (*Livre des merveilles* manner), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-8-dry-tree.png` (same chapter's LdM marvel-lens style); `manuscript/assets/plates/I-5-caliph-treasure.png`
   - **Scene:** Walled mountain valley orchard, gilded Gothic-imagined pavilions, four conduits of water/wine/milk/honey, musicians, waking youth.

7. **`I-9b`** (Ch. I-9) — *Natural Badakhshan red spinel ("balas ruby") crystal in marble matrix*
   - **Tradition / Format:** Ilkhanid Persian manuscript / natural-history study (*Jami' al-Tawarikh* mineral palette on aged paper), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-9-balas-mines.png` (same chapter's Ilkhanid paper ground & Badakhshan rock/mineral palette)
   - **Scene:** Close-up natural-history vignette of translucent rose-red octahedral spinel crystals embedded in pale white-and-ochre Badakhshan marble, beside a brass merchant's scale.

8. **`I-10e`** (Ch. I-10) — *Jade gatherers wading in snowmelt streams at Cotan / Pein*
   - **Tradition / Format:** Dunhuang / Uyghur Buddhist mural manner, `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-11-lop-spirits.png` (Dunhuang mineral-pigment plaster style); `manuscript/assets/plates/I-10-pamier-crossing.png`
   - **Scene:** Men in rolled-up oasis tunics wading knee-deep in a braided glacial stream feeling for smooth white and green nephrite cobbles, with a broker sorting stones on the bank beside pack-mules.

9. **`I-12c`** (Ch. I-12) — *Mongol steppe camp on the move with felt gers and black-felt ox-wagons*
   - **Tradition / Format:** Ilkhanid Persian painting (*Jami' al-Tawarikh* manner), `4:3`
   - **Disk style refs:** `manuscript/assets/plates/I-12-cane-divination.png` (same chapter's Ilkhanid style); `manuscript/assets/plates/I-10-pamier-crossing.png`
   - **Avoid:** bent-pole Turkic yurts (use straight-poled Mongol *ger* silhouette), Safavid turbans.

10. **`I-13e`** (Ch. I-13) — *The Bacsi levitate golden goblets across the banquet hall at Chandu*
    - **Tradition / Format:** Yuan court painting (YC), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/I-13-mares-milk-libation.png` (same chapter's Yuan court style); `manuscript/assets/plates/I-3-presentation-at-kaiping.png`
    - **Character cues:** `python3 tools/characters.py cue cublay 1275` (c. 60).
    - **Avoid:** Ming/Qing yellow-tiled Forbidden City roofs, legible calligraphy.

---

### Volume II (19 `GEN` slots)

11. **`II-1e`** (Ch. II-1) — *Cublay incensing and kissing the Gospels at Easter*
    - **Tradition / Format:** Yuan court painting (YC), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-1-nayan-elephant-tower.png`; `manuscript/assets/plates/I-3-presentation-at-kaiping.png`
    - **Character cues:** `python3 tools/characters.py cue cublay 1287` (c. 72, heavy).
    - **Avoid:** Ming/Qing hall, legible text in the Gospel book.

12. **`II-2e`** (Ch. II-2) — *Midnight curfew lantern-bearer hailed by Dadu gate patrol*
    - **Tradition / Format:** Yuan *jiehua* ruled-line architecture & ink-and-colour, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-2-green-mount.png` (same chapter's *jiehua* style); `manuscript/assets/plates/II-6-pulisanghin-bridge.png`
    - **Avoid:** Qing queues, Ming/Qing red palace walls.

13. **`II-3d`** (Ch. II-3) — *Threshold wardens and silk-muffled cupbearers in the banquet hall*
    - **Tradition / Format:** Yuan court painting (YC), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-3-white-feast-procession.png` (same chapter's Yuan court style); `manuscript/assets/plates/I-3-presentation-at-kaiping.png`
    - **Scene:** Two tall *dahan* wardens with staves flanking the wooden hall threshold; kneeling noble cupbearers wearing gold-silk cloths tied over mouths and nostrils.

14. **`II-3e`** (Ch. II-3) — *Unchained "lion" (tiger) kneeling before Cublay’s dais*
    - **Tradition / Format:** Yuan court painting (YC), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-3-white-feast-procession.png`; `manuscript/assets/plates/II-9-dogs-and-tiger.png` (for tiger rendering)
    - **Character cues:** `python3 tools/characters.py cue cublay 1280` (must depict a striped Asian tiger, not an African lion).

15. **`II-4d`** (Ch. II-4) — *Covered tiger-cart with little companion dog approaching game downwind*
    - **Tradition / Format:** Yuan court painting (Liu Guandao manner), `4:3`
    - **Disk style refs:** `manuscript/assets/public-domain/II-04_npm-liu-guandao-hunt.jpg` (`CC BY 4.0` NPM, style & Mongol riders/animals); `manuscript/assets/plates/II-9-dogs-and-tiger.png`
    - **Scene:** Two-wheeled wooden cart with raised cloth cover holding a striped tiger and a small companion dog, riders on stocky Mongol horses nearby.

16. **`II-4e`** (Ch. II-4) — *Toscaol falcon-watcher and Bularguchi lost-property banner at Cachar Modun*
    - **Tradition / Format:** Yuan court painting (YC), `4:3`
    - **Disk style refs:** `manuscript/assets/public-domain/II-04_npm-liu-guandao-hunt.jpg`; `manuscript/assets/plates/I-13-mares-milk-libation.png`
    - **Avoid:** legible script on the high *Bularguchi* banner, bent-pole Turkic yurts.

17. **`II-5a`** (Ch. II-5) — *Yam foot-runner with brass bell-girdle at a relay booth*
    - **Tradition / Format:** Yuan woodblock illustration (*Quanxiang pinghua*, 1321–23 manner), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-5-paper-money.png` (same chapter's Yuan woodblock *pinghua* style)
    - **Avoid:** legible Chinese characters/cartouches, modern paper texture.

18. **`II-5e`** (Ch. II-5) — *Midnight assassination of Ahmad Fanakati (Achmath) in Dadu*
    - **Tradition / Format:** Yuan woodblock (*pinghua*) or Yuan court painting, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-5-paper-money.png`; `manuscript/assets/plates/II-1-nayan-elephant-tower.png`
    - **Scene:** Torchlit hall, impostor on dais, bearded Central Asian minister kneeling before him, Chenchu/Wang Zhu striking, Cogatai with bow at doorway.

19. **`II-6a`** (Ch. II-6) — *Roofed bridge market of Sindafu (Chengdu)*
    - **Tradition / Format:** Yuan literati landscape / *jiehua* handscroll, `16:9` cropped to `2:1`
    - **Disk style refs:** `manuscript/assets/plates/II-6-pulisanghin-bridge.png` (same chapter); `manuscript/assets/plates/II-12-kiang-trackers.png`
    - **Avoid:** Qing roofs, Qing queues, legible shop signs.

20. **`II-7a`** (Ch. II-7) — *Stamped salt-cake currency of Caindu*
    - **Tradition / Format:** Dali kingdom scroll idiom (Zhang Shengwen manner), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-7-exploding-bamboo.png` (same chapter's Dali idiom)
    - **Scene:** Brine boiling pans, domed half-pound salt loaves being stamped, a mountain buyer chipping a corner off a salt loaf over a broth pot. (No legible stamps/script.)

21. **`II-7f`** (Ch. II-7) — *Couvade and split wooden debt-tally in Zardandan*
    - **Tradition / Format:** Dali kingdom / southwestern scroll idiom, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-7-exploding-bamboo.png`; `manuscript/assets/plates/II-9-dogs-and-tiger.png`
    - **Scene:** Timber house interior: father in bed cradling newborn receiving neighbours while mother serves rice wine; split notched wooden tally stick on a low table.

22. **`II-8e`** (Ch. II-8) — *Capturing stampeded war elephants with Mien mahouts*
    - **Tradition / Format:** Pagan temple murals (13th-c. Bagan ochre/red/green/black on plaster), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-8-vochan-battle.png` (same chapter's Pagan mural style)
    - **Scene:** Felled trees blocking jungle path, war elephants with broken wooden howdahs, captured Burmese mahouts with ankus hooks calming them while Mongol horsemen watch.

23. **`II-9d`** (Ch. II-9) — *Full-body dragon, lion, and bird tattooing in Caugigu*
    - **Tradition / Format:** Dali kingdom / southwestern Buddhist scroll idiom, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-9-dogs-and-tiger.png` (same chapter); `manuscript/assets/plates/II-7-exploding-bamboo.png`
    - **Scene:** Upland market street showing Tai/southwestern townsfolk with blue-black dragon, lion, and bird needlework tattoos on bare arms, chests, and necks.

24. **`II-10e`** (Ch. II-10) — *Foundling officers logging birth horoscopes for exposed infants in Kinsay*
    - **Tradition / Format:** Southern Song academy painting (Ma Yuan / Xia Gui elegiac silk album-leaf), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-10-song-envoys.png` (same chapter's Southern Song academy style)
    - **Avoid:** legible calligraphy on slips, Qing dress.

25. **`II-11e`** (Ch. II-11) — *Salt barges clearing customs at Yanju’s Lianghuai salt wharves*
    - **Tradition / Format:** Yuan literati / city-genre ink-and-colour on silk, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-12-kiang-trackers.png`; `manuscript/assets/plates/II-14-zayton-harbour.png`
    - **Avoid:** legible seals/banners, Qing queues.

26. **`II-12e`** (Ch. II-12) — *Silk folders packing oiled-paper bolts onto mule pack-frames at Changan (Jiaxing)*
    - **Tradition / Format:** Yuan literati handscroll (Zhao Mengfu / Qian Xuan manner), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-12-kiang-trackers.png` (same chapter); `manuscript/assets/plates/II-13-west-lake-barges.png`

27. **`II-13a`** (Ch. II-13) — *Fire alarm watchtower and night bridge-watch in Kinsay*
    - **Tradition / Format:** Song–Yuan city-genre scroll (*Qingming shanghe tu* tradition, dusk/night ink-and-colour on silk), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-13-west-lake-barges.png` (same chapter); `manuscript/assets/plates/II-14-zayton-harbour.png`
    - **Avoid:** Ming/Qing roofs, queues, legible signs.

28. **`II-13e`** (Ch. II-13) — *Hemp-clad mourners burning paper horses, armour, and spirit money*
    - **Tradition / Format:** Song–Yuan city-genre scroll (ink and light colour on silk), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-13-west-lake-barges.png` (same chapter)

29. **`II-15a`** (Ch. II-15) — *Six-dog bearskin courier sledge crossing the frozen mire of Conchi*
    - **Tradition / Format:** Ilkhanid Persian (*Jami' al-Tawarikh*) landscape miniature, `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-15-aijaruc-wrestling.png` (same chapter's Ilkhanid style); `manuscript/assets/plates/I-10-pamier-crossing.png`
    - **Scene:** Flat runnerless wooden toboggan lined with shaggy bearskin, six large dogs in traces pulling across frozen bog, station-keeper leading ahead among dark subarctic pines.

---

### Volume III (6 `GEN` slots)

30. **`III-1b`** (Ch. III-1) — *Chipangu’s Golden Palace (As Imagined)*
    - **Tradition / Format:** French Gothic marvel lens (*Livre des merveilles* manner), `3:4`
    - **Disk style refs:** `manuscript/assets/plates/I-5-caliph-treasure.png`; `manuscript/assets/plates/I-8-dry-tree.png`; `materials/references/ref_I-02_omont1907-pl1-f1r-page.jpg` (`edit OK`)
    - **Scene:** Fantastic medieval European imagining of a Japanese island palace roofed and paved with plates of beaten gold, surrounded by sea.

31. **`III-4e`** (Ch. III-4) — *Arrival of the Ceylon relics at Cambaluc (1284)*
    - **Tradition / Format:** Yuan court painting (YC), `16:9` cropped to `2:1`
    - **Disk style refs:** `manuscript/assets/plates/II-3-white-feast-procession.png`; `manuscript/assets/plates/III-9-court-farewell-two-tablets.png`
    - **Scene:** Procession outside Dadu gate: yellow-robed monks, Christian clerics, and citizens welcoming a covered relic chest and green stone alms-bowl. (No Ming yellow tiles, no legible banners.)

32. **`III-5b`** (Ch. III-5) — *Arabian warhorses landed on the Maabar shore*
    - **Tradition / Format:** Chola temple mural idiom (flat ochre, red, green, black on plaster), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/III-5-pearl-divers.png` (same chapter's Chola mural style)
    - **Avoid:** Hindu deity figures, crowns/halos, legible script, European ships.

33. **`III-5d`** (Ch. III-5) — *The chalk circle around the king’s horse (dharnā debt arrest)*
    - **Tradition / Format:** Chola temple mural idiom (flat ochre, red, green, black on plaster), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/III-5-pearl-divers.png` (same chapter's Chola mural style)
    - **Scene:** Bare-torsoed jewelled king halting his horse inside a white chalk circle drawn on the ground by a foreign merchant. (No deities/halos.)

34. **`III-8c`** (Ch. III-8) — *Sun-drying sardines on the southern Arabian shore*
    - **Tradition / Format:** Baghdad school (al-Wasiti *Maqamat* manner), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/III-8-hormos-windcatchers.png` (same chapter's Baghdad school style)
    - **Scene:** Fishermen spreading heaps of small silvery fish to dry on a shingle beach beside sewn boats, while pack-camels and horses feed on dried fish nearby.

35. **`III-9b`** (Ch. III-9) — *Cocachin’s farewell to the Polos at Ghazan’s camp*
    - **Tradition / Format:** Ilkhanid Persian (*Jami' al-Tawarikh* manner), `4:3`
    - **Disk style refs:** `manuscript/assets/plates/II-15-aijaruc-wrestling.png` (Ilkhanid camp/court style); `materials/references/ref_II-chabi_npm-yuan-empress-album.jpg` (`edit OK`, *boqta* reference for married Mongol noblewoman)
    - **Character cues:** `python3 tools/characters.py cue marco 1293`, `niccolo 1293`, `maffeo 1293`, `cocachin 1293` (note: after marriage to Ghazan she wears the *boqta* headdress).
    - **Avoid:** Safavid turbans, legible script.
```
