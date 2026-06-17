import keyword

python_words = [
    "print",
    "range",
    "input",
    "len",
    "int",
    "float",
    "str"
]

python_words.extend(
    keyword.kwlist
)

print(
    sorted(set(python_words))
)