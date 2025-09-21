
import streamlit as st

st.set_page_config(page_title="Hello Streamlit", page_icon="👋", layout="centered")

st.title("✅ Streamlit Cloud — Hello World")
st.write("If you can see this, your Cloud deploy works.")

with st.expander("Quick self-test"):
    st.write("Try uploading an image (this stays in memory only):")
    up = st.file_uploader("Image", type=["png","jpg","jpeg"])
    if up:
        st.image(up, caption=f"Uploaded: {up.name}", use_column_width=True)

st.success("All good! Now you can replace this file with your trading journal app.")
