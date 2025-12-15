import streamlit as st

st.title("📝 User Registration Form")

with st.form(key="user_form"):
    name = st.text_input("Enter the Name")
    email = st.text_input("Enter the Email")
    age = st.number_input("Enter the Age", min_value=1, step=1)

    submit = st.form_submit_button("Submit")

# -------- FORM LOGIC --------
if submit:
    if name and email and age:
        st.success("✅ Form submitted successfully!")
        st.write("Name:", name)
        st.write("Email:", email)
        st.write("Age:", age)
    else:
        st.error("❌ Invalid details. Please fill all fields.")
