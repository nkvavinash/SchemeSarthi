from googletrans import Translator

translator = Translator()

def to_hindi(text):
    return translator.translate(text, dest="hi").text
