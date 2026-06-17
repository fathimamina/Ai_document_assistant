import streamlit as st
import requests

st.title("📄 AI Document Assistant")

# ---------- UPLOAD PDF ----------
uploaded_file = st.file_uploader("Upload PDF")

if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            "application/pdf"
        )
    }

    res = requests.post(
        "http://localhost:8000/upload",
        files=files
    )

    st.write("Status Code:", res.status_code)

    if res.status_code == 200:
        data = res.json()
        st.success(data["message"])
    else:
        st.error("Upload failed")
        st.write(res.text)


# ---------- ASK QUESTION ----------
query = st.text_input("Ask something from PDF")

if st.button("Ask"):

    res = requests.get(
        "http://localhost:8000/ask",
        params={"query": query}
    )

    st.write("Status Code:", res.status_code)

    if res.status_code == 200:

        data = res.json()

        st.subheader("Answer")
        st.write(data["answer"])

        with st.expander("Retrieved Context"):
            st.write(data["context"])

    else:
        st.error("Question failed")
        st.write(res.text)