import os

TEXT = """GOLDEN TAMARIND-KECAP FRIED RICE: yolk-coated grains, shallot crunch.
400g cold rice; 3 yolks+1 egg; 100g lap cheong; 120g prawns; 80g peas; 4 spring onions; 3 garlic; 15g ginger; 2 shallots; 1 chilli.
Glaze: 1 Tbsp kecap; 2 tsp tamarind; 1 Tbsp soy; 1 tsp fish sauce; 1/2 tsp pepper; lime wedge.
1) Massage yolks into rice till yellow, separate. Shallots in 2 Tbsp oil, med 3 min, crisp; out, keep oil.
2) Med-high: sausage 2 min browned; out. Max heat: prawns 1 min pink; out. Egg: 15-sec scramble; out.
3) Max heat, smoking: garlic, ginger, chilli 15 sec. Rice: spread, 30 sec still, toss; x4 (4 min) till dancing.
4) Glaze round hot rim: darken, smoke 10 sec; toss 30 sec glossy. Sausage, prawns, egg, peas back 1 min. Off heat: spring onions, shallots, lime.
Variations: A) Char siu: 120g swaps sausage. B) Veggie: 200g mushrooms seared hard; soy swaps fish sauce.
Tips: 1 Separate: yolk coat + cold rice. 2 Smoky: smoking wok, glaze on bare rim. 3 Never soggy: glaze ~3 Tbsp; peas frozen last."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
