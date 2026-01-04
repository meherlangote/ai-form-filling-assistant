import streamlit as st
import requests

st.set_page_config(page_title="AI Form Filling Assistant", layout="centered")
st.title("🧾 AI-Powered Form Filling Assistant")
st.write("Upload Aadhaar / PAN to auto-fill a government form")

# -------------------------
# File Upload
# -------------------------
uploaded_files = st.file_uploader(
    "Upload Aadhaar / PAN (Image or PDF)",
    type=["png", "jpg", "jpeg", "pdf"],
    accept_multiple_files=True
)

# -------------------------
# Extract Information
# -------------------------
if st.button("Extract Information"):
    if not uploaded_files:
        st.warning("Please upload at least one document")
    else:
        files = []
        for f in uploaded_files:
            f.seek(0)
            files.append(("files", (f.name, f.read(), f.type)))
        with st.spinner("Extracting details..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/extract-and-map",
                    files=files
                )
                response.raise_for_status()
                data = response.json()
                st.session_state.extracted_data = data.get("extracted_data", {})
                st.session_state.form_ready = True
                st.session_state.auto_fill_clicked = False

                # Initialize empty form fields
                st.session_state.form_fields = {
                    "name": "",
                    "father_name": "",
                    "dob": "",
                    "gender": "",
                    "aadhaar": "",
                    "pan": "",
                    "phone": "",
                    "email": "",
                    "address": "",
                }
                st.success("Information extracted successfully")
            except requests.exceptions.RequestException as e:
                st.error(f"Error contacting backend: {e}")

# -------------------------
# Dummy Form Section
# -------------------------
if st.session_state.get("form_ready"):
    st.subheader("📄 Dummy Government Form")

    # Auto-Fill Button
    if st.button("Auto-Fill Form"):
        st.session_state.auto_fill_clicked = True
        # Copy extracted values into form fields
        extracted = st.session_state.extracted_data
        for key in st.session_state.form_fields.keys():
            if key == "address":
                st.session_state.form_fields[key] = extracted.get(key, {}).get("line1", "")
            else:
                st.session_state.form_fields[key] = extracted.get(key, {}).get("value", "")

    # -------------------------
    # Render Form with pre-filled values
    # -------------------------
    with st.form("dummy_form"):
        form_values = {}
        for key, val in st.session_state.form_fields.items():
            label = key.replace("_", " ").title()
            if key == "address":
                form_values[key] = st.text_area(label, value=val, key=f"form_{key}")
            else:
                form_values[key] = st.text_input(label, value=val, key=f"form_{key}")

        submit = st.form_submit_button("Confirm Form Data")

    if submit:
        st.session_state.final_form = form_values.copy()
        st.success("Form ready for download!")

# -------------------------
# Download PDF
# -------------------------
if st.session_state.get("final_form"):
    st.markdown("---")
    st.subheader("📥 Download Filled Form")
    try:
        response = requests.post(
            "http://127.0.0.1:8000/download",
            json=st.session_state.final_form
        )
        response.raise_for_status()
        st.download_button(
            label="Download PDF",
            data=response.content,
            file_name="filled_form.pdf",
            mime="application/pdf"
        )
    except requests.exceptions.RequestException as e:
        st.error(f"Failed to download PDF: {e}")
