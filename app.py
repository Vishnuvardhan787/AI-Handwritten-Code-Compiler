import streamlit as st
import easyocr
import tempfile
import subprocess
import os
from streamlit_ace import st_ace

# ---------------------------------
# PAGE SETUP
# ---------------------------------

st.set_page_config(
    page_title="AI Handwritten Code Compiler",
    layout="wide"
)

st.title("AI Handwritten Code Compiler")

# ---------------------------------
# SESSION STATE
# ---------------------------------

if "editor_code" not in st.session_state:
    st.session_state.editor_code = ""

# ---------------------------------
# LOAD OCR MODEL ONCE
# ---------------------------------

@st.cache_resource
def load_reader():
    return easyocr.Reader(['en'])

reader = load_reader()

# ---------------------------------
# FILE INPUT
# ---------------------------------

uploaded_files = st.file_uploader(
    "Upload Handwritten Code Images",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)
camera_image = st.camera_input(
    "Or Take A Photo"
)

# ---------------------------------
# PYTHON EXECUTION
# ---------------------------------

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

        if result.stderr:
            return result.stderr

        return result.stdout

    except Exception as e:

        return str(e)

def execute_java(code):

    try:

        java_file = "Main.java"

        with open(java_file, "w") as f:
            f.write(code)

        compile_result = subprocess.run(
            ["javac", java_file],
            capture_output=True,
            text=True
        )

        if compile_result.stderr:
            return compile_result.stderr

        run_result = subprocess.run(
            ["java", "Main"],
            capture_output=True,
            text=True
        )

        return run_result.stdout

    except Exception as e:

        return str(e)

# ---------------------------------
# IMAGE SOURCE
# ---------------------------------
combined_ocr_text = ""

if uploaded_files:

    for uploaded_image in uploaded_files:

        st.image(
            uploaded_image,
            caption=uploaded_image.name,
            width=300
        )

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".jpg"
        ) as tmp_file:

            tmp_file.write(
                uploaded_image.getbuffer()
            )

            image_path = tmp_file.name

        result = reader.readtext(
            image_path
        )

        page_text = ""

        for item in result:
            page_text += item[1] + "\n"

        combined_ocr_text += (
            "\n\n# NEW PAGE\n\n"
            + page_text
        )

    ocr_text = combined_ocr_text
# ---------------------------------
# LOAD OCR INTO EDITOR
# ---------------------------------

if st.session_state.editor_code == "":
    st.session_state.editor_code = combined_ocr_text

# ---------------------------------
# LANGUAGE SELECTOR
# ---------------------------------
language = st.selectbox(
    "Select Language",
    ["Python", "Java"]
)

editor_language = (
    "python"
    if language == "Python"
    else "java"
)
edited_code = st_ace(
    value=st.session_state.editor_code,
    language=editor_language,
    theme="monokai",
    height=400
)

st.info(f"Execution Mode: {language}")

# ---------------------------------
# CODE EDITOR
# ---------------------------------



st.session_state.editor_code = edited_code

# ---------------------------------
# BUTTONS
# ---------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    run_clicked = st.button(
        "▶ Run Code"
    )

with col2:

    clear_clicked = st.button(
        "🗑 Clear"
    )

with col3:

    st.download_button(
        label="💾 Download",
        data=edited_code,
        file_name="code.py",
        mime="text/plain"
    )

# ---------------------------------
# CLEAR BUTTON
# ---------------------------------

if clear_clicked:

    st.session_state.editor_code = ""

    st.rerun()

# ---------------------------------
# RUN BUTTON
# ---------------------------------

if run_clicked:

    if language == "Python":

        output = execute_python(
            edited_code
        )

        st.subheader(
            "Program Output"
        )

        st.code(output)

    elif language == "Java":
        output = execute_java(
        edited_code
    )

        st.subheader("Console")

        st.code(output)

        st.warning(
            "Java support will be added in the next phase."
        )