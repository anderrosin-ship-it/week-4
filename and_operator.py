username = input("Sisesta kasutajanimi:")
password = input("Sisesta parool:")

# Pesastatud if-laused
if username == "user":
    if password == "1234":
        print("Welcome!")
    else:
        print("Access denied!")
else:
    print("Access denied!")

# Sama kontroll and-operaatoriga
if username == "user" and password == "1234":
    print("Welcome!")
else:
    print("Access denied!")
