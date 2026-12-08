
from src.preprocessing.chunker import split_text_into_chunks


sample_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 10

chunks = split_text_into_chunks(
    sample_text,
    chunk_size=50,
    overlap=10
)

print("Number of chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}")
    print("Length:", len(chunk))
    print("Text:", chunk)

assert len(chunks) > 1
assert len(chunks[0]) == 50
assert chunks[0][40:] == chunks[1][:10]

print("\nChunking test passed!")
