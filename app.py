import streamlit as st

# Title
st.title("🚀 My First Streamlit App")

# Text
st.write("Welcome to Streamlit!")

# User Input
name = st.text_input("Enter your name")

# Button
if st.button("Submit"):
    st.success(f"Hello, {name} 👋")

# Slider
age = st.slider("Select your age", 1, 100, 25)

# Display Age
st.write(f"Your age is: {age}")

# Checkbox
if st.checkbox("Show Message"):
    st.info("Streamlit is super easy and fun!")
