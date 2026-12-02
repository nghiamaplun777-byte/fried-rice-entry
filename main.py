import os

LINE = (
    "Seriously Upgraded Fried Rice (serves 2): Sauce: 2 tbsp soy sauce, 1 tsp dark soy, "
    "1 tsp sugar, 1/2 tsp white pepper, 1 tsp sesame oil. You need 3 cups cold cooked rice, "
    "2 eggs, 150 g diced chicken or prawns, 1 cup frozen peas and sweetcorn, 3 spring onions, "
    "2 garlic cloves, 1 tsp grated ginger, 2 tbsp neutral oil. Heat a wok on high until smoking; "
    "scramble eggs in 1 tbsp oil for 30 seconds, set aside. Sear protein 2 minutes, add garlic, "
    "ginger and vegetables for 1 minute. Add rice and remaining oil; press flat, leave 1 minute "
    "for smoky edges, then toss 2 minutes. Pour sauce around the wok's edge, toss 1 minute, "
    "fold in egg and spring onions. Variations: kimchi and gochujang instead of peas; or pineapple, "
    "cashews and curry powder. Tips: day-old cold rice stays separate; never crowd the wok; "
    "sauce on the hot metal, not the rice, keeps grains dry, separate and smoky."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
