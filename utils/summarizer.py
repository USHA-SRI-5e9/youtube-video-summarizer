from transformers import pipeline

# Load model once (this may take time first run)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text):
    # Split large transcript into chunks
    max_chunk = 1000
    text_chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]

    summaries = []

    for chunk in text_chunks:
        summary = summarizer(
            chunk,
            max_length=150,
            min_length=40,
            do_sample=False
        )
        summaries.append(summary[0]['summary_text'])

    return "\n".join(summaries)