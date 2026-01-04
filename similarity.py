import numpy as np

def build_similarity_list():
    pairs = [
        ("king", "queen"),
        ("man", "woman"),
        ("paris", "france"),
        ("tokyo", "japan"),
        ("apple", "fruit"),
        ("car", "vehicle"),
        ("dog", "cat"),
        ("big", "large"),
        ("run", "sprint"),
        ("book", "novel"),
        ("water", "ocean"),
        ("cold", "hot"),
        ("light", "dark"),
        ("fast", "slow"),
        ("old", "young"),
        ("teacher", "student"),
        ("doctor", "patient"),
        ("pilot", "plane"),
        ("chef", "kitchen"),
        ("movie", "film"),
        ("red", "blue"),
        ("summer", "winter"),
        ("morning", "night"),
        ("coffee", "tea"),
    ]

    Sentences = [
        ("I love eating pizza", "Pizza is my favorite food"),
        ("Machine learning is hard", "AI requires deep study"),
        ("The sky is blue", "Clouds are white"),
        ("Cats sleep a lot", "Dogs are loyal companions"),
        ("Python is a programming language", "JavaScript runs in browsers"),
        ]

    Unrelated = [
        ("king", "pizza"),
        ("computer", "ocean"),
        ("happy", "car"),
        ("paris", "apple"),
        ("dog", "quantum"),
        ("book", "fire"),
        ("teacher", "coffee"),
        ("music", "gravity"),
        ("summer", "laptop"),
        ("phone", "mountain")
    ]

    return pairs, Sentences, Unrelated


def cosine_similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a) * np.linalg.norm(b))

