print("Lista zakupów")
zakupy = {
    "piekarnia": ["chleb", "pączek", "bułki"],
    "warzywniak": ["marchew", "seler", "rukola"]
}
liczba_produktów = 0

for sklep, produkty in zakupy.items():
    produkty_cap = [p.capotalize() for p in produkty]
    print(f"Idę do {sklep.capitalize()} i kupuję tam: {', '.join(produkty_cap)}")
    liczba_produktów += len(produkty)
    print(f"W sumie kupuję{liczba_produktów} produktów.")