# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-food-no/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> ovos-teacher-data-food-no

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **Matvaretabellen** (Norway), packed
as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher).


The data is not ours. It keeps its own licence (Open data – source must be credited (Matvaretabellen, Mattilsynet); licence name to be confirmed), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Næringsinnhold fra Matvaretabellen, Mattilsynet (www.matvaretabellen.no). Nutrient values from the Norwegian Food Composition Table, Mattilsynet.

Source: Matvaretabellen, Mattilsynet (Norwegian Food Safety Authority) – <https://www.matvaretabellen.no>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-no = "ovos_teacher_data_food_no:DATA"
```

`ovos_teacher_core.data.get("food-no")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (nb, nn, no). The Cooking Teacher picks
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_no/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_no/data/` is Open data – source must be credited (Matvaretabellen, Mattilsynet); licence name to be confirmed.
