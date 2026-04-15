from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text, lang):
    try:
        result = translator.translate(text, dest=lang)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(txt):
    try:
        result = translator.detect(txt)
        return f"Detected(lang={result.lang}, confidence={result.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang):
    lang_lower = lang.lower()
    if lang_lower in LANGUAGES:
        return LANGUAGES[lang_lower].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower:
            return code
    return "Мову не знайдено"

if __name__ == "__main__":
    print("--- Приклад ---")
    txt = "Доброго дня. Як справи?"
    lang = "en"
    
    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("en"))
    print(CodeLang("English"))

    print("\n--- Переклад ---")
    user_txt = input("Введіть текст для перекладу: ")
    user_lang = input("Введіть мову (код або назву, наприклад 'pl' або 'Polish'): ")
    
    print("\nРезультат:")
    print(LangDetect(user_txt))
    print(f"Переклад: {TransLate(user_txt, user_lang)}")
    print(f"Код/Назва введеної мови: {CodeLang(user_lang)}")