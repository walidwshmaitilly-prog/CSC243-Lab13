def main():
    try:
        with open("snacks.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File not found.")
        return

    rows = []
    sold = {}
    kinds = {}

    for line in lines:
        cleaned = line.strip()
        if not cleaned:
            continue

        parts = [p.strip() for p in cleaned.split(",")]
        if len(parts) != 3:
            continue

        name, snack, raw_amount = parts
        try:
            amount = int(raw_amount)
        except ValueError:
            continue

        rows.append((name, snack, amount))
        sold[name] = sold.get(name, 0) + amount
        kinds.setdefault(snack, []).append(name)

    print(len(rows))
    print(f"Sold: {sold}")
    print(f"Kinds: {kinds}")
    print(len(kinds.get("chips", [])))

    with open("big.txt", "w", encoding="utf-8") as out_file:
        for name, _, amount in rows:
            if amount >= 3:
                out_file.write(f"{name}\n")


if __name__ == "__main__":
    main()
