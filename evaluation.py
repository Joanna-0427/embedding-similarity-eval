from embedding import get_embeddings
from similarity import build_similarity_list, cosine_similarity


def main():
    pairs, Sentences, Unrelated = build_similarity_list()
    print("Embeddings & Similarity:")
    print('Choose "1" to evaluate words similarity')
    print('Choose "2" to evaluate sentences similarity')
    print('Choose "3" to evaluate unrelated words similarity')
    print('Choose "0" to exit')
    print("=" * 70)

    while True:
        num = input('>')
        if num == '1':
            texts = pairs
        elif num == '2':
            texts = Sentences
        elif num == '3':
            texts = Unrelated
        elif num == '0':
            return
        else:
            return print('Please Choose right number.')


        all_texts = sorted(set([word for pair in texts for word in pair]))
        embeddings = get_embeddings(all_texts)
        if embeddings is None:
            print("Embedding failed. Check API key.")
            return
        emb_dict = dict(zip(all_texts,embeddings))

        similarity = []
        for a, b in texts:
            sim = cosine_similarity(emb_dict[a],emb_dict[b])
            similarity.append((a,b,sim))
        
        similarity.sort(key=lambda x:x[2],reverse = True)

        print("\nTop 10 Most Similar Pairs:")
        for i, (a, b, sim) in enumerate(similarity[:10],1):
            print(f"{i:2}.'{a}'-'{b}'-{sim:.4f}")

        print("\nBottom 10 Most Least Pairs:")
        for i, (a, b, sim) in enumerate(similarity[-10:],1):
            print(f"{i:2}.'{a}'-'{b}'-{sim:.4f}")


        print('\nAnalogy Ranks:')
        analogy_targets = [("king", "queen"), ("man", "woman"), ("paris", "france")]
        #Time complexity:O(T)
        top_ranks = {}
        for i, (a,b,_) in enumerate(similarity,1):
            if (a,b) not in top_ranks:
                top_ranks[(a,b)] = i
            if (b,a) not in top_ranks:
                top_ranks[(b,a)] = i
        #Time complexity:O(1)
        ranks = []
        for target in analogy_targets:
            rank = top_ranks.get(target,'Not in the list.')
            print(f"{target} → rank {rank}")
            ranks.append(rank)
        
        success = all(isinstance(r, int) and r <= 10 for r in ranks)
        print(f"\nTarget: Key analogies in top 10")
        print(f"BINARY SUCCESS: {'YES' if success else 'NO'}")




if __name__ == '__main__':
    main()
