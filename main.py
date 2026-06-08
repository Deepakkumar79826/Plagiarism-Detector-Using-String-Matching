import re


# ----------------------------------
# File Reading
# ----------------------------------

def read_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


# ----------------------------------
# Text Cleaning
# ----------------------------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s.]", "", text)
    return text


# ----------------------------------
# Sentence Splitting
# ----------------------------------

def split_sentences(text):
    return [s.strip() for s in text.split(".") if s.strip()]


# ----------------------------------
# KMP Algorithm
# ----------------------------------

def compute_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):

    n = len(text)
    m = len(pattern)

    if m == 0:
        return True

    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < n:

        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            return True

        elif i < n and text[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return False


# ----------------------------------
# Similarity Calculation
# ----------------------------------

def plagiarism_check(original, submitted):

    matched = []

    original_sentences = split_sentences(original)

    for sentence in original_sentences:

        if kmp_search(submitted, sentence):
            matched.append(sentence)

    similarity = (
        len(matched)
        / max(len(original_sentences), 1)
    ) * 100

    return similarity, matched


# ----------------------------------
# Main Program
# ----------------------------------

def main():

    try:

        original = clean_text(
            read_file("documents/original.txt")
        )

        submitted = clean_text(
            read_file("documents/submitted.txt")
        )

        score, matches = plagiarism_check(
            original,
            submitted
        )

        print("\nPLAGIARISM REPORT")
        print("-" * 40)

        print(f"\nSimilarity: {score:.2f}%")

        print("\nMatched Sentences:\n")

        if matches:
            for sentence in matches:
                print(f"- {sentence}")
        else:
            print("No matched content found.")

        report_content = []
        report_content.append("PLAGIARISM REPORT")
        report_content.append("-" * 40)
        report_content.append("")
        report_content.append(
            f"Similarity: {score:.2f}%"
        )
        report_content.append("")
        report_content.append("Matched Sentences:")
        report_content.append("")

        if matches:
            for sentence in matches:
                report_content.append(
                    f"- {sentence}"
                )
        else:
            report_content.append(
                "No matched content found."
            )

        with open(
            "outputs/report.txt",
            "w",
            encoding="utf-8"
        ) as report:

            report.write(
                "\n".join(report_content)
            )

        print("\nReport Saved Successfully")
        print(
            "Location: outputs/report.txt"
        )

    except FileNotFoundError:
        print(
            "Error: Input files not found."
        )
        print(
            "Make sure documents/original.txt and documents/submitted.txt exist."
        )

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()