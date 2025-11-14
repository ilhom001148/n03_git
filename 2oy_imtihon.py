import json
import re

def all_card():
    try:
        with open("n01.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_card(data):
    with open("n01.json", "w") as f:
        json.dump(data, f, indent=4)

def valid_card(card):
    return bool(re.fullmatch(r"\d{16}", card))

def add_user():
    data = all_card()
    card = input("karta raqamini kiriting: ")
    if not valid_card(card):
        return
    if card in data:
        return
    name = input("Ism: ")
    if not name:
        return

    password = input("Parol (kamida 3 belgi): ")
    if len(password) < 3:
        return

    try:
        balance_input = input("Boshlangich balans: ")
        balance = float(balance_input) if balance_input else 0.0
    except:
        return

    data[card] = {
        "ism": name,
        "parol": password,
        "balans": balance,
        "blocked": False
    }
    save_card(data)
    print(f"{name}")

def view_users():
    data = all_card()
    if not data:
        return
    for k, v in data.items():
        print("=" * 35)
        print(f"Karta: {k}")
        print(f"Ism: {v.get('ism')}")
        print(f"Balans: {v.get('balans')}")
        print(f"Bloklangan: {'Ha' if v.get('blocked') else 'Yo‘q'}")
    print("=" * 35)

def login():
    data = all_card()
    card = input("Karta raqamini kiriting: ")
    if not valid_card(card):
        return None
    if card not in data:
        return None
    if data[card].get("blocked"):
        return None
    for i in range(3):
        parol = input("Parol: ")
        if parol == data[card].get("parol"):
            return card, data[card]
        else:
            print(f"Parol notogri ")
    data[card]["blocked"] = True
    save_card(data)
    return None

def check_balance():
    card, info = login()
    if not card:
        return
    print(f"joriy balans: {info.get('balans')}")

def deposit_money():
    data = all_card()
    card, info = login()
    if not card:
        return
    try:
        summa = float(input("qoshiladigan summa: ").strip())
        if summa <= 0:
            return
    except:
        return
    info["balans"] = float(info.get("balans", 0)) + summa
    data[card] = info
    save_card(data)
    print(f"{summa} qoshildi. Yangi balans: {info['balans']}")

def withdraw_money():
    data = all_card()
    card, info = login()
    if not card:
        return
    try:
        summa = float(input("yechiladigan summa: ").strip())
        if summa <= 0:
            return
    except ValueError:
        return
    jami = summa * 1.01
    balans = float(info.get("balans", 0))
    if balans < jami:
        return
    info["balans"] = balans - jami
    data[card] = info
    save_card(data)
    print(f"{summa} yechildi. qoldiq: {info['balans']}")

def atm():
    while True:
        print('''\n=== BANKOMAT MENYUSI ===
1. Kartalarni ko‘rish
2. Karta qo‘shish
3. Balansni ko‘rish
4. Pul qo‘shish
5. Pul yechish
6. Chiqish
''')
        tanlov = input("Tanlov: ").strip()
        if tanlov == "1":
            view_users()
        elif tanlov == "2":
            add_user()
        elif tanlov == "3":
            check_balance()
        elif tanlov == "4":
            deposit_money()
        elif tanlov == "5":
            withdraw_money()
        elif tanlov == "6":
            print("Dastur yopildi")
            break
        else:
            print("Notogri tanlov")
atm()
