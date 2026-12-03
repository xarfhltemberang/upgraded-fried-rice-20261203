import os

TEXT = """Miso-Brown Butter Fried Rice (serves 2)
3 cups cold cooked rice, loosened. Sauce: 1 tbsp white miso, 1 tbsp soy, 1 tsp honey, 1 tsp rice vinegar, 1/2 tsp gochugaru, 1 tbsp water. 2 lap cheong (80g) diced; 2 eggs+pinch salt, beaten; 3/4 cup edamame; 1/2 cup diced carrot; 4 scallions, whites/greens apart; 3 garlic cloves minced; 1 tsp ginger; 1 tbsp butter; 1 tbsp oil; 1 tsp sesame oil; 1/2 tsp lemon zest.
1. Medium heat: crisp lap cheong 3 min; remove, keep fat.
2. High heat+oil: scramble eggs 30 sec; remove.
3. Butter till nutty (~1 min); carrot, scallion whites, garlic, ginger, 1 min.
4. Rice in one layer, toast 90 sec undisturbed; add edamame, sauce round hot edge, toss 2 min till glossy/smoky.
5. Return sausage/egg, scallion greens, sesame oil, zest; toss 30 sec.
Variations: 150g shrimp instead (1 min/side); vegetarian: 150g hard-browned mushrooms+extra edamame.
Tips: cold dry rice+hot wok=separate grains; undisturbed toast+edge sauce=smoke; never crowd/cover—steam=soggy."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
