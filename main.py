import os

TEXT = """CRISP-SHARD SMOKY FRIED RICE: 1/3 crisps, folded last - fluffy, chewy, crunchy.
400g cold rice; 100g lap cheong; 120g prawns; 2 eggs; 80g peas; 4 spring onions; 3 garlic minced; 15g ginger.
Sauce: 2 Tbsp light soy; 1 tsp each dark soy/fish sauce/sugar/sesame oil; 1/2 tsp white pepper.
1) Wok max heat, smoking: 1 Tbsp oil, press 130g rice flat 90 sec, golden-crisp. Shard; aside.
2) Med-high: sausage 2 min caramelised; prawns 1 min pink; out. Eggs+pinch salt: 20-sec soft scramble in the fat; out.
3) Max heat: garlic+ginger 15 sec. Rest of rice: spread, 30 sec still, toss; x3 (3 min) till toasted, jumping.
4) Sauce round wok wall: sizzle, smoke; 30-sec toss. Sausage, prawns, egg, peas back 1 min. Off heat: spring onions, shards.
Variations: A) Kimchi-bacon: bacon swaps in, 80g kimchi in, no sugar. B) Mushroom-miso: 200g mushrooms, miso for soy.
Tips: 1 Separate: day-old rice, clumps broken up. 2 Smoky: sauce on bare metal, pan uncrowded. 3 Never soggy: sauce ~3 Tbsp; peas frozen last."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
