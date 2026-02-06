import streamlit as st
from main import process_user_input

st.set_page_config(
    page_title="Agentic AI – Social & Economic Support",
    layout="centered"
)

st.title("🤖 Agentic AI for Social & Economic Problems")
st.write(
    "This system uses multiple AI agents to provide guidance on "
    "emotional stress, employment, elderly care, welfare schemes, and safety."
)

# User input box
user_input = st.text_area(
    "Describe your problem:",
    placeholder="Example: I am unemployed and feeling mentally stressed...",
    height=150
)

# Button
if st.button("Get Support"):
    with st.spinner("Analyzing your problem..."):
        response = process_user_input(user_input)

    st.subheader("AI Response")
    st.write(response)
