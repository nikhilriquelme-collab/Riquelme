
import streamlit as st

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="🧮"
)

st.title("🧮 Smart Calculator")
st.write("Welcome to my first Python website!")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operation = st.selectbox(
    "Select an operation",
    ["Addition", "Subtraction",
     "Multiplication", "Division"]
)

if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
    elif operation == "Subtraction":
        result = num1 - num2
    elif operation == "Multiplication":
        result = num1 * num2
    elif operation == "Division":
        if num2 == 0:
            result = "Cannot divide by zero"
        else:
            result = num1 / num2

    st.success(f"Result: {result}")

st.divider()
st.caption("Created using Python and Streamlit")
