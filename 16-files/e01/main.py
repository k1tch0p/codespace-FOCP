from io import StringIO
with StringIO("First note\nSecond note\n") as file:
    text = file.read()
    print(len(text.splitlines()))
    