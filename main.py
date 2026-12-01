"""Entry for make.fun bounty "One Pack, One Seriously Upgraded Bowl".
Entry text (draft v1): One pack, seriously upgraded. Broth: 400 ml water, seasoning, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chili flakes, squeeze of lime. Protein: 1 egg, 80 g sliced chicken or tofu. Veg: handful spinach, 2 spring onions. Topping: fried shallots, sesame seeds. Boil water on high (2 min), add noodles, cook 2 min only. Drain half the broth, stir seasoning in. Medium heat: add chicken, simmer 2 min. Add spinach 30 sec. Soft egg: boil separately 6 min, halve. Assemble: noodles, broth, chicken, spinach, egg, shallots, sesame. Variations: (1) peanut: 1 tbsp peanut butter in broth; (2) tom yum: lime leaf, extra lime, chili. Tips: never cook noodles over 2 min or they go soggy; keep broth hot so flavors stay rich; balance salt with lime, not more seasoning.
Limit: 1-1000 characters. No trailing newline is written.
"""
import os
ENTRY = "One pack, seriously upgraded. Broth: 400 ml water, seasoning, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chili flakes, squeeze of lime. Protein: 1 egg, 80 g sliced chicken or tofu. Veg: handful spinach, 2 spring onions. Topping: fried shallots, sesame seeds. Boil water on high (2 min), add noodles, cook 2 min only. Drain half the broth, stir seasoning in. Medium heat: add chicken, simmer 2 min. Add spinach 30 sec. Soft egg: boil separately 6 min, halve. Assemble: noodles, broth, chicken, spinach, egg, shallots, sesame. Variations: (1) peanut: 1 tbsp peanut butter in broth; (2) tom yum: lime leaf, extra lime, chili. Tips: never cook noodles over 2 min or they go soggy; keep broth hot so flavors stay rich; balance salt with lime, not more seasoning."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
