
from deep_translator import MyMemoryTranslator

print("================================")
print("   LANGUAGE TRANSLATION TOOL")
print("================================")

# Get the sentence from the user
text = input("\nEnter a sentence to translate: ")

# Get source and target language codes
source = input("Enter source language code (en): ").lower().strip()
target = input("Enter target language code (ta): ").lower().strip()

# Convert short codes into supported language names
language_codes = {
    "en": "english",
    "ta": "tamil india",
    "hi": "hindi",
    "te": "telugu",
    "ml": "malayalam",
    "kn": "kannada",
    "fr": "french",
    "es": "spanish",
    "de": "german",
    "ja": "japanese",
    "ko": "korean",
    "zh": "chinese simplified"
}

# Map the language codes
source = language_codes.get(source, source)
target = language_codes.get(target, target)

try:
    # Create translator
    translator = MyMemoryTranslator(
        source=source,
        target=target
    )

    # Translate the sentence
    translated_text = translator.translate(text)

    # Display the result
    print("\n================================")
    print("       TRANSLATION RESULT")
    print("================================")
    print("Original Text:", text)
    print("Translated Text:", translated_text)
    print("================================")

except Exception as e:
    print("\nTranslation Error:", e)
    print("Please check your language codes and try again.")
