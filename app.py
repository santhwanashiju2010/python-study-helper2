def add(a, b):
  return a + b


def save_note(note, filename="my_notes.txt"):
  with open(filename, "a", encoding="utf-8") as f:
    f.write(note + "\n")
  print("Note saved successfully!")


# Test run
print("Sum:", add(25, 45))
save_note("Finished revising Physics chapter today.")
