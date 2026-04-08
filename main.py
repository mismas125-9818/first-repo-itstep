print("Hello World")

try:
    user_input = int(input("Please enter your age: "))
    raise Exception("Napáčite sa vystraznému trojuholíku")
    print(f"tvoj rok narodenia je: {2026 - user_input}")

except ValueError:
    print("Prosim vloz cislo")
except:
    print("Uhm neviem o sa stalo: ")