from pypdf import PdfReader
import pyttsx3

reader = PdfReader("cuento_una_hoja.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text() or ""

engine = pyttsx3.init()

engine.save_to_file(text, "audiobook.wav")
engine.runAndWait()

print("Audiobook Created!")