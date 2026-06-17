def detect_language(code):

    code = code.lower()

    # Python
    if "print(" in code:
        return "Python"

    if "def " in code:
        return "Python"

    if "import " in code:
        return "Python"

    # Java
    if "system.out.println" in code:
        return "Java"

    if "public class" in code:
        return "Java"

    if "public static void main" in code:
        return "Java"

    # C++
    if "cout <<" in code:
        return "C++"

    if "#include" in code:
        return "C++"

    if "using namespace std" in code:
        return "C++"

    return "Unknown"


code = '''
cout << "Hello";
'''

language = detect_language(code)

print("Detected Language:")
print(language)