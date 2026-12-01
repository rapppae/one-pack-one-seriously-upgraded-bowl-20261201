"""Entry for make.fun bounty "One Pack, One Seriously Upgraded Bowl".
Entry text (revised v2): One pack, seriously upgraded. Broth boost: 400 ml water, seasoning, 1 tsp soy sauce, 1 tsp sesame oil, 1 garlic clove minced, 1/2 tsp chili flakes, squeeze of lime. Protein: 1 egg, 80 g sliced chicken or tofu. Veg: handful spinach, 2 spring onions sliced. Topping: fried shallots, sesame seeds. Boil water on high (2 min), add noodles, cook 2 min only, no more. Drain half the broth, stir seasoning in off heat. Medium heat: add chicken, simmer 2 min until just cooked. Add spinach 30 sec to wilt. Soft egg: boil separately 6 min, cool, halve. Assemble: noodles, broth, chicken, spinach, egg, shallots, sesame, extra chili oil if you like heat. Variations: (1) peanut: whisk 1 tbsp peanut butter into hot broth; (2) tom yum: lime leaf, extra lime, chili. Tips: never cook noodles past 2 min or they go soggy; serve at once while broth is steaming hot; balance salt with lime, not more seasoning.
Limit: 1-1000 characters. No trailing newline is written.
"""
import os
ENTRY = "One pack, seriously upgraded. Broth boost: 400 ml water, seasoning, 1 tsp soy sauce, 1 tsp sesame oil, 1 garlic clove minced, 1/2 tsp chili flakes, squeeze of lime. Protein: 1 egg, 80 g sliced chicken or tofu. Veg: handful spinach, 2 spring onions sliced. Topping: fried shallots, sesame seeds. Boil water on high (2 min), add noodles, cook 2 min only, no more. Drain half the broth, stir seasoning in off heat. Medium heat: add chicken, simmer 2 min until just cooked. Add spinach 30 sec to wilt. Soft egg: boil separately 6 min, cool, halve. Assemble: noodles, broth, chicken, spinach, egg, shallots, sesame, extra chili oil if you like heat. Variations: (1) peanut: whisk 1 tbsp peanut butter into hot broth; (2) tom yum: lime leaf, extra lime, chili. Tips: never cook noodles past 2 min or they go soggy; serve at once while broth is steaming hot; balance salt with lime, not more seasoning."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
