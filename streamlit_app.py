

import streamlit as st
import json
from deep_translator import MyMemoryTranslator

# Page configuration
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Language codes
language_codes = {
    "English": "english",
    "Tamil": "tamil india",
    "Hindi": "hindi",
    "Telugu": "telugu",
    "Malayalam": "malayalam",
    "Kannada": "kannada",
    "French": "french",
    "Spanish": "spanish",
    "German": "german",
    "Japanese": "japanese",
    "Korean": "korean"
}

# Session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Heading
st.title("🌍 Language Translator")
st.caption("Translate text between multiple languages easily.")

st.divider()

# Language selection
col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "From Language",
        list(language_codes.keys()),
        index=0
    )

with col2:
    target = st.selectbox(
        "To Language",
        list(language_codes.keys()),
        index=1
    )

# Input text
st.subheader("Enter Your Text")

input_text = st.text_area(
    "Type something to translate:",
    height=150,
    placeholder="Enter your sentence here..."
)

# Translate button
if st.button("🔄 Translate", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Please select two different languages.")

    else:
        try:
            translator = MyMemoryTranslator(
                source=language_codes[source],
                target=language_codes[target]
            )

            result = translator.translate(input_text)

            st.session_state.result = result

            st.session_state.history.append({
                "original": input_text,
                "translated": result,
                "source": source,
                "target": target
            })

        except Exception as e:
            st.error(f"Translation failed: {e}")

# Display translation
if "result" in st.session_state:
    st.subheader("Translated Text")

    st.success(st.session_state.result)

    # Copy translation button
    translated_text = json.dumps(st.session_state.result)

    st.components.v1.html(
        f"""
        <button id="copyBtn" style="
            padding: 10px 18px;
            background-color: #ff4b4b;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 15px;">
            📋 Copy Translation
        </button>

        <script>
            const text = {translated_text};

            document.getElementById("copyBtn").onclick = async function() {{
                try {{
                    await navigator.clipboard.writeText(text);
                    this.innerText = "✅ Copied!";
                }} catch (error) {{
                    const area = document.createElement("textarea");
                    area.value = text;
                    document.body.appendChild(area);
                    area.select();

                    const success = document.execCommand("copy");
                    area.remove();

                    this.innerText = success
                        ? "✅ Copied!"
                        : "❌ Copy failed";
                }}
            }};
        </script>
        """,
        height=60
    )

    # Download translation
    st.download_button(
        label="⬇️ Download Translation",
        data=st.session_state.result,
        file_name="translation.txt",
        mime="text/plain",
        use_container_width=True
    )

# Translation history
st.divider()
st.subheader("📚 Translation History")

if st.session_state.history:

    for item in reversed(st.session_state.history):
        with st.expander(
            f"{item['source']} → {item['target']}"
        ):
            st.write("Original:", item["original"])
            st.write("Translation:", item["translated"])

else:
    st.info("Your translation history will appear here.")
