from utils.transcript import get_transcript
from utils.summarizer import summarize_text

def main():
    url = input("Enter YouTube URL: ")

    print("\nFetching transcript...")
    transcript = get_transcript(url)

    print("\nGenerating summary...\n")
    summary = summarize_text(transcript)

    print("===== SUMMARY =====\n")
    print(summary)

if __name__ == "__main__":
    main()