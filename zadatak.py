loyalty_members = {"Alice", "Bob", "Charlie"}

kupac = input("Unesite ime kupca: ")

if kupac in loyalty_members:
    print("Kupac je clan loyalty programa.")
    print("Dobijate popust od 10%.")
else:
    print("Kupac nije clan loyalty programa.")
    print("Nema popusta.")

          