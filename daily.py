date = input("Enter today's date: ")
mood = input("How you rate your mood today from 1 to 10?:  ")
thoughts = input("Let your thoughts flow:\n")
with open(f"journal/{date}.txt", "w") as file:
    file.write(f"{date} mood: {mood}" + (2 * "\n"))
    file.writelines(thoughts)


