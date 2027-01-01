note = input("Write a note: ")

with open("diary.txt", "a") as f:
    f.write(note + "\n")

print("Note saved")