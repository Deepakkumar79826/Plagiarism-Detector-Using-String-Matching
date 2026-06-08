from kmp import kmp_search


def calculate_similarity(original_sentences,
                         submitted_text):

    matched = []

    for sentence in original_sentences:

        if kmp_search(submitted_text,
                      sentence):

            matched.append(sentence)

    percentage = (
        len(matched)
        /
        max(len(original_sentences), 1)
    ) * 100

    return percentage, matched