import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Willie Smit - Research Profile",
    page_icon="🔬"
)

# Profile Photo
st.image("https://scholar.googleusercontent.com/citations?view_op=medium_photo&user=1bnsiAEAAAAJ&citpid=1", width=100)

# Header
st.title("Willie Smit")
st.subheader("Stellenbosch University")
st.write("Department of Mechanical and Mechatronic Engineering")

# Research Areas
st.write("### Research Areas")
st.write("Heliostat Optics")
st.write("Multirotors")
st.write("Industrial Drone Applications")

st.divider()

# Publications and Contact
st.write("### LinkedIn Profile")
st.link_button("View LinkedIn Profile", "https://www.linkedin.com/in/willie-smit-48b258a9/")   

st.write("### Publications")
st.link_button("View Google Scholar Profile", "https://scholar.google.com/citations?user=1bnsiAEAAAAJ&hl=en")

st.write("### Contact")
st.write("wjsmit@sun.ac.za")