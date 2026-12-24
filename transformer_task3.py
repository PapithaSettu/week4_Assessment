import numpy as np
import matplotlib.pyplot as plt
from transformers import pipeline

np.random.seed(42)

# ==========================================
# 1. SINGLE-HEAD SELF-ATTENTION
# ==========================================

print("\n===== SINGLE-HEAD SELF-ATTENTION =====")

# Four tokens, eight dimensions
X = np.random.rand(4, 8)

Wq = np.random.rand(8, 8)
Wk = np.random.rand(8, 8)
Wv = np.random.rand(8, 8)

Q = X @ Wq
K = X @ Wk
V = X @ Wv

d = Q.shape[1]

scores = (Q @ K.T) / np.sqrt(d)

# Row-wise softmax
exp_scores = np.exp(scores - np.max(scores, axis=1, keepdims=True))
attention_weights = exp_scores / np.sum(
    exp_scores, axis=1, keepdims=True
)

attention_output = attention_weights @ V

print("Attention Weights (4x4):")
print(attention_weights)

print("\nRow Sums:")
print(np.sum(attention_weights, axis=1))

print("\nAttention Output:")
print(attention_output)

assert np.allclose(
    attention_weights.sum(axis=1), 1.0
)

print("\nSingle-head attention completed!")


# ==========================================
# 2. MULTI-HEAD ATTENTION (2 HEADS)
# ==========================================

print("\n===== MULTI-HEAD ATTENTION =====")

num_heads = 2
head_dim = 4

head_outputs = []

for head in range(num_heads):

    Wq_head = np.random.rand(8, head_dim)
    Wk_head = np.random.rand(8, head_dim)
    Wv_head = np.random.rand(8, head_dim)

    Q_head = X @ Wq_head
    K_head = X @ Wk_head
    V_head = X @ Wv_head

    head_scores = (
        Q_head @ K_head.T
    ) / np.sqrt(head_dim)

    head_exp = np.exp(
        head_scores -
        np.max(head_scores, axis=1, keepdims=True)
    )

    head_weights = head_exp / np.sum(
        head_exp, axis=1, keepdims=True
    )

    head_output = head_weights @ V_head

    head_outputs.append(head_output)

# Concatenate both heads
concatenated = np.concatenate(head_outputs, axis=1)

# Output projection
Wo = np.random.rand(8, 8)

multi_head_output = concatenated @ Wo

print("Number of Heads:", num_heads)
print("Concatenated Shape:", concatenated.shape)
print("Output Projection Shape:", multi_head_output.shape)
print("Multi-head Output:")
print(multi_head_output)

print("\nMulti-head attention completed!")


# ==========================================
# 3. SINUSOIDAL POSITIONAL ENCODING
# ==========================================

print("\n===== POSITIONAL ENCODING =====")

positions = 10
dimensions = 8

PE = np.zeros((positions, dimensions))

for pos in range(positions):

    for i in range(0, dimensions, 2):

        angle = pos / (
            10000 ** (i / dimensions)
        )

        PE[pos, i] = np.sin(angle)
        PE[pos, i + 1] = np.cos(angle)

print("Positional Encoding Shape:", PE.shape)
print(PE)

# Plot positional encoding
plt.figure(figsize=(10, 5))

plt.imshow(PE, aspect="auto", cmap="viridis")

plt.colorbar(label="Encoding Value")
plt.xlabel("Dimensions")
plt.ylabel("Position")
plt.title("Sinusoidal Positional Encoding")

plt.tight_layout()
plt.savefig("positional_encoding.png")

plt.close()

print("\nPositional encoding completed!")
print("Plot saved as positional_encoding.png")



# 4. HUGGING FACE BERT FILL-MASK


print("\n===== BERT FILL-MASK =====")

fill_mask = pipeline(
    "fill-mask",
    model="bert-base-uncased"
)

bert_result = fill_mask(
    "The capital of France is [MASK]."
)

print("Input: The capital of France is [MASK].")
print("BERT Predictions:")

for item in bert_result[:3]:
    print(item["token_str"], item["score"])

print("\nBERT fill-mask completed!")



# 5. HUGGING FACE GPT-2 TEXT GENERATION

print("\n===== GPT-2 TEXT GENERATION =====")

generator = pipeline(
    "text-generation",
    model="gpt2"
)

gpt_result = generator(
    "Artificial Intelligence is",
    max_new_tokens=40,
    num_return_sequences=1,
    pad_token_id=50256
)

print("GPT-2 Generated Text:")
print(gpt_result[0]["generated_text"])

print("\nGPT-2 text generation completed!")



# 6. TRANSFORMER CONCEPTS


print("\n===== TRANSFORMER CONCEPTS =====")

explanations = [
    "1. Encoder-only models like BERT understand and represent input text.",
    "2. Decoder-only models like GPT generate text one token at a time.",
    "3. Transformers use self-attention to identify relationships between tokens.",
    "4. Multi-head attention captures different relationships simultaneously.",
    "5. Unlike RNNs, transformers can process tokens in parallel during training.",
    "6. Transformers handle long-range dependencies more effectively than traditional RNNs."
]

for line in explanations:
    print(line)


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n===================================")
print("TASK 3 - FINAL SUMMARY")
print("===================================")

print("Single-head attention: Completed")
print("Multi-head attention: Completed")
print("Positional encoding: Completed")
print("BERT fill-mask: Completed")
print("GPT-2 text generation: Completed")
print("Transformer explanations: Completed")

print("\nAll Transformer concepts completed successfully!")