## 31 December 2026

- Tokenization: converting text into tokens and numerical token IDs.
- Padding and truncation: making input sequences a consistent length so they can be processed together.
  - Why fixed lengths? Neural networks process batches as tensors, which need consistent dimensions.
- Tensors: multidimensional numerical data structures used in PyTorch.
- Batching: dividing datasets into smaller groups for training.
  - Why batching? It makes training more memory-efficient and allows the model to update its weights incrementally.
- Multi-label classification: a sentence can have multiple emotion labels.
- Multi-hot encoding: representing 28 emotions using a vector of 0s and 1s.
- Data preprocessing: preparing text and labels for model training.