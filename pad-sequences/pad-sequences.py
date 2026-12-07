import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    N = len(seqs)

    if N == 0:
        return np.zeros((0, 0), dtype=int)

    if max_len is None:
        max_len = 0
        for i in range(N):
            max_len = max(max_len, len(seqs[i]))
        
    padded = np.full((N, max_len), pad_value, dtype=int)
    
    for i in range(N):
        row = seqs[i]
        length = len(row)

        keep = min(length, max_len)
        padded[i, :keep] = row[:keep]


    return padded

        
            