TRANSLATIONS = {
    "sk": {
        "choose_lang": "🌐 Vyberte jazyk rozhrania:",
        "lang_changed": "✅ Jazyk bol zmenený na Slovenčinu.",
        "btn_ok": "✅ V poriadku",
        "btn_no": "❌ Nie",
        "check_done": "✅ Kontrola bola dokončená. Správa bola podpísaná! Pekný deň!",
        "reminder": "⏰ Pripomienka: denná kontrola budovy ešte nebola dokončená! Dokončite ju prosím do {deadline}.",
        "questions": [
            "Na prvom poschodí fungujú vypínače?",
            "Funguje núdzové osvetlenie na 2. poschodí?",
            "Sú všetky hasiace prístroje v poriadku?",
            "Na druhom poschodí fungujú všetky toalety?",
            "Je vlhkosť vzduchu v budove v norme?"
        ]
    },
    "en": {
        "choose_lang": "🌐 Select interface language:",
        "lang_changed": "✅ Language changed to English.",
        "btn_ok": "✅ OK",
        "btn_no": "❌ No",
        "check_done": "✅ Inspection completed. Report signed! Have a nice day!",
        "reminder": "⏰ Reminder: daily building inspection is not completed yet! Please finish it by {deadline}.",
        "questions": [
            "Do the light switches work on the 1st floor?",
            "Does the emergency lighting work on the 2nd floor?",
            "Are all fire extinguishers in good condition?",
            "Do all toilets work on the 2nd floor?",
            "Is the building air humidity within normal limits?"
        ]
    },
    "ua": {
        "choose_lang": "🌐 Оберіть мову інтерфейсу:",
        "lang_changed": "✅ Мову змінено на Українську.",
        "btn_ok": "✅ В порядку",
        "btn_no": "❌ Ні",
        "check_done": "✅ Перевірку завершено. Звіт підписано! Гарного дня!",
        "reminder": "⏰ Нагадування: щоденний контроль будівлі ще не завершено! Будь ласка, виконайте перевірку до {deadline}.",
        "questions": [
            "Чи працюють вимикачі на першому поверсі?",
            "Чи працює аварійне освітлення на 2-му поверсі?",
            "Чи всі вогнегасники в порядку?",
            "Чи працюють усі туалети на другому поверсі?",
            "Чи вологість повітря в будівлі в нормі?"
        ]
    }
}

def t(key: str, lang: str = "sk", **kwargs):
    lang_dict = TRANSLATIONS.get(lang, TRANSLATIONS["sk"])
    text = lang_dict.get(key, TRANSLATIONS["sk"].get(key, key))
    if isinstance(text, str) and kwargs:
        return text.format(**kwargs)
    return text