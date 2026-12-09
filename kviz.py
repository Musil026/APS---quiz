otazky = [
    {
        "otazka": "najdi slovo s písmenem (j)",
        "moznosti": {
            "a": "ne",
            "b": "--> jo <--",
            "c": "ne",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "De ti OPS?",
        "moznosti": {
            "a": "ano",
            "b": "trochu",
            "c": "ne",
        },
        "spravna_odpoved": "c",
    },
    {
        "otazka": "jseš chytrý?",
        "moznosti": {
            "a": "ano",
            "b": "nevim",
            "c": "ne",
        },
        "spravna_odpoved": "b",
    },
]

skore = 0
maximalni_skore = len(otazky)

# Výpis a vyhodnocení všech otázek
for polozka in otazky:
    print(polozka["otazka"])
    print("a) " + polozka["moznosti"]["a"])
    print("b) " + polozka["moznosti"]["b"])
    print("c) " + polozka["moznosti"]["c"])

    odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ")

    if odpoved.lower() == polozka["spravna_odpoved"]:
        print("Správně!")
        skore = skore + 1
    else:
        print("Špatně!")

    print()

print("Získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")
if skore == maximalni_skore:
    print("Good boy")
elif maximalni_skore -1 <= skore <= maximalni_skore:
    print("skoro")
elif maximalni_skore -3 <= skore <= maximalni_skore -1:  
    print("Bad Boy")
elif maximalni_skore -3 <= skore <= maximalni_skore -3:
    print("no coment")