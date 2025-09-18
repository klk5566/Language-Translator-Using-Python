from googletrans import Translator, LANGUAGES

def translate_text(text, source_lang='auto', target_lang='en'):

    try:
        translator = Translator()
        translation = translator.translate(text, src=source_lang, dest=target_lang)
        return translation.text
    except Exception as e:
        return f"Error during translation: {str(e)}"

if __name__ == "__main__":
    
    text_to_translate = "Hallo, wie geht es dir heute?"
    translated_text = translate_text(text_to_translate, source_lang='de', target_lang='en')
    print(f"Original text (German): {text_to_translate}")
    print(f"Translated text (English): {translated_text}")
    text_to_translate = "Hello, how are you today?"
    translated_text = translate_text(text_to_translate, source_lang='en', target_lang='de')
    print(f"\nOriginal text (English): {text_to_translate}")
    print(f"Translated text (German): {translated_text}")
    print("\nSupported languages:")
    for lang_code, lang_name in LANGUAGES.items():
        print(f"{lang_code}: {lang_name}")