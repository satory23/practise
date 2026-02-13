class BlockTranspositionCipher:
    def __init__(self, text, key, decrypt=False):
        self.text = text
        self.key = key
        self.decrypt = decrypt
        self.block_size = len(key)

        if not self.key.isalpha():
            raise ValueError("Ключ должен состоять только из английских букв")
        lower_key = self.key.lower()
        if len(set(lower_key)) != len(lower_key):
            raise ValueError("Буквы в ключе должны быть уникальны (без учёта регистра)")

        self.key_indices = [ord(ch.lower()) - ord('a') for ch in key]

        sorted_positions = sorted(range(self.block_size), key=lambda i: self.key_indices[i])
        self.perm_enc = sorted_positions
        self.perm_dec = [0] * self.block_size
        for i, p in enumerate(self.perm_enc):
            self.perm_dec[p] = i

        self._blocks_count = (len(text) + self.block_size - 1) // self.block_size
        self._current_block = 0

    def __iter__(self):
        self._current_block = 0
        return self

    def __next__(self):
        if self._current_block >= self._blocks_count:
            raise StopIteration

        start = self._current_block * self.block_size
        end = start + self.block_size
        block = self.text[start:end]

        if len(block) < self.block_size:
            block = block.ljust(self.block_size)

        perm = self.perm_dec if self.decrypt else self.perm_enc

        new_block = [''] * self.block_size
        for new_pos, old_pos in enumerate(perm):
            new_block[new_pos] = block[old_pos]

        self._current_block += 1
        return ''.join(new_block)