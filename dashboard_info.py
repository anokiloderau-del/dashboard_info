import streamlit as st

st.title("📍 Informasi Lokasi")
st.subheader("Putu Jumbo - Jalan Bali, Madiun")

st.write("Putu Jumbo adalah salah satu tempat kuliner populer di Jalan Bali, Madiun.")
st.write("Menyediakan jajanan tradisional khas Bali dengan cita rasa autentik.")

st.markdown("""
**Alamat:** Jalan Bali, Madiun  
**Jam buka:** 10.00 - 22.00 WIB  
**Telepon:** 0812-3456-7890
""")

# Link ke Google Rating
st.markdown("[👉 Lihat Rating di Google](https://www.google.com/search?q=putu+jumbo+jalan+bali+madiun&oq=putu+jumbo+jalan+bali+madiun&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIICAEQABgWGB4yCggCEAAYgAQYogQyCggDEAAYgAQYogQyCggEEAAYgAQYogQyBwgFEAAY7wUyBwgGEAAY7wXSAQg1NjAwajBqOagCBrACAfEFeNzlOrKc0jQ&sourceid=chrome&ie=UTF-8)")

rating = st.slider("Berikan rating tempat ini:", 1, 5, 3)
st.write("⭐ Rating Anda:", rating)
