
from src.preprocessing.text_cleaner import clean_text


sample_text = """
    Artificial   Intelligence

Machine Learning\t\tis a branch of AI.



Deep Learning uses neural networks.
"""

cleaned_text = clean_text(sample_text)

print("Original text:")
print(repr(sample_text))

print("\nCleaned text:")
print(repr(cleaned_text))

assert "Artificial Intelligence" in cleaned_text
assert "Machine Learning is a branch of AI." in cleaned_text
assert "\n\n\n" not in cleaned_text

print("\nText cleaning test passed!")
