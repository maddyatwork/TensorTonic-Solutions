def wordpiece_tokenize(text: str, vocab: dict,
                       unk_token: str = "[UNK]", max_word_length: int = 100) -> list:
    """
    Returns the WordPiece tokens as a list of strings.
    """
    words = text.lower().split(" ")
    res = []

    def tokenize(word):
        n = len(word)
        ans = []
        if n > max_word_length:
            return [unk_token]
        is_start = True
        i = 0
        while i < n:
            j = n - 1
            if is_start:
                while i <= j and word[i:j + 1] not in vocab:
                    j -= 1
                if j < i:
                    return [unk_token]
                ans.append(word[i:j + 1])
                is_start = False
            else:
                while i <= j and "##" + word[i:j + 1] not in vocab:
                    j -= 1
                if j < i:
                    return [unk_token]
                ans.append("##" + word[i:j + 1])
            i = j + 1 
        return ans

    for word in words:
        res.extend(tokenize(word))

    return res