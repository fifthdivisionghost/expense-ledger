import ledger

PATH = "ledger.txt"


def main():
    while True:
        choice = input("\n1) Add expense  2) Report  q) Quit: ").strip()
        if choice == "1":
            try:
                entry = ledger.make_entry(input("Category: "), input("Amount: "),
                                          input("Note (optional): "))
            except ledger.LedgerError as error:
                print(f"Not saved: {error}.")
            else:
                ledger.append(PATH, entry)
                print("Saved.")
        elif choice == "2":
            entries, bad = ledger.load(PATH)
            print(ledger.report(entries) if entries else "No expenses yet.")
            if bad:
                print("Skipped unreadable lines:", *bad)
        elif choice == "q":
            break
        else:
            print("Pick 1, 2 or q.")


if __name__ == "__main__":
    main()
