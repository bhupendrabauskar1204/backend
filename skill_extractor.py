from keybert import KeyBERT
import re

# load AI model
kw_model = KeyBERT()

def clean_skill(skill):

    skill = skill.lower()

    # remove numbers
    if re.search(r"\d", skill):
        return False

    # remove very short words
    if len(skill) < 3:
        return False

    # remove common resume words
    bad_words = [
        "student","experience","team","role","course","internship",
        "member","project","projects","education","training"
    ]

    if skill in bad_words:
        return False

    return True


def extract_skills(text):

    keywords = kw_model.extract_keywords(
        text,
        keyphrase_ngram_range=(1,2),   # detect phrases
        stop_words="english",
        top_n=30
    )

    skills = []

    for word, score in keywords:

        if clean_skill(word):
            skills.append(word)

    return list(set(skills))