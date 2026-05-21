import re
class TextCleaner:
    @staticmethod
    def clean(text):
        text=re.sub(r"\n+","\n",text)
        text=re.sub(r" +"," ",text)
        text=re.sub(r"\n\d+\n","\n",text)
        return text.strip()