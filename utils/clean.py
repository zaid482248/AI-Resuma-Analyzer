import re

def clean_text(text):
    text = re.sub(r"\s+", " ", text)  # multiple spaces/newlines ko single space bana do
    return text.strip()










