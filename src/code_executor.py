import subprocess
import tempfile
import os


def execute_python(code):

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False
        ) as f:

            f.write(code)

            filename = f.name

        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True
        )

        os.remove(filename)

        return result.stdout

    except Exception as e:

        return str(e)


code = '''
print("hello")
'''

output = execute_python(code)

print("Program Output:")
print(output)