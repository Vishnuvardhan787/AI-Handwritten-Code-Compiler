def validate_python(code):

    try:

        compile(
            code,
            "<string>",
            "exec"
        )

        return True, "Valid Python Code"

    except Exception as e:

        return False, str(e)


code = 'print("hello")'

status, message = validate_python(code)

print("Code:")
print(code)

print("\nValidation Status:")
print(status)

print("\nMessage:")
print(message)