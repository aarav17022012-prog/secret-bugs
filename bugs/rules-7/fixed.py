def type_text(commands):
    typed = []
    removed = []
    for command in commands:
        if command == "UNDO":
            if typed:
                removed.append(typed.pop())
        elif command == "REDO":
            if removed:
                typed.append(removed.pop())
        else:
            typed.append(command)
            removed = []
    return "".join(typed)
