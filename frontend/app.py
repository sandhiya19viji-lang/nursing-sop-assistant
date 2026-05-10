import streamlit as st
import requests

st.title("Nursing SOP Assistant")

# Role Selection
role = st.selectbox(
    "Select Role",
    ["Nurse", "Admin"]
)

st.write("Logged in as:", role)

# Chat History
if "history" not in st.session_state:
    st.session_state.history = []

# Question Input
question = st.text_input("Ask your question:")

# Submit Button
if st.button("Submit"):

    response = requests.get(
        "http://127.0.0.1:8000/ask",
        params={"q": question}
    )

    data = response.json()

    # Show Answer
    st.write(data["answer"])

    # Show Source
    if data["source"]:
        st.caption(f"Source: {data['source']}")

    # Save Chat History
    st.session_state.history.append({
        "question": question,
        "answer": data["answer"]
    })

    # Feedback Feature
    feedback = st.radio(
        "Was this answer helpful?",
        ("Yes", "No")
    )

    if st.button("Submit Feedback"):
        st.success("Feedback submitted successfully!")

# Display Chat History
st.subheader("Chat History")

for item in st.session_state.history:
    st.write("Q:", item["question"])
    st.write("A:", item["answer"])