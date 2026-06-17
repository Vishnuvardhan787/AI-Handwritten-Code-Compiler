def correct_code(text):

    corrections = {
        "pxint": "print",
        "xint": "print",
        "pr1nt": "print",
        "rangc": "range"
    }

    words = text.lower().split()

    print("Words:", words)

    corrected_words = []

    for word in words:

        if word in corrections:
            print("Matched:", word, "->", corrections[word])
            corrected_words.append(corrections[word])
        else:
            corrected_words.append(word)

    return " ".join(corrected_words)