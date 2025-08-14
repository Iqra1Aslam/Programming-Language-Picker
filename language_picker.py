import streamlit as st

# Title
st.title("Programming Language Picker 🎯")

# Description
st.write("Select your favorite programming language and see a short description.")

# Dropdown for language selection
language = st.selectbox(
    "Choose a language:",
    ["Python", "JavaScript", "Java", "C++", "Go", "Rust"]
)

# Display description based on selection
if language == "Python":
    st.success("🐍 Python: Easy to learn, powerful, great for AI, data science, and web apps.")
elif language == "JavaScript":
    st.success("⚡ JavaScript: Runs in browsers, perfect for interactive websites and Node.js apps.")
elif language == "Java":
    st.success("☕ Java: Popular for large-scale enterprise applications.")
elif language == "C++":
    st.success("🚀 C++: High performance, used for system programming and game development.")
elif language == "Go":
    st.success("🐹 Go: Fast, compiled, great for backend and cloud applications.")
elif language == "Rust":
    st.success("🦀 Rust: Memory-safe and fast, loved by system programmers.")

# Button to confirm choice
if st.button("Confirm Choice"):
    st.balloons()
    st.write(f"You picked **{language}**! 🚀")


























