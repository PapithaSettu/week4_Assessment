Week 4 – Weekly Assessment: LLM Fundamentals:

Overview

This assessment covers Large Language Model (LLM) fundamentals, tokenization, model capabilities and limitations, transformer architecture, and prompt engineering through practical Python implementations.

Concepts Covered

- Foundation Models and Model Families
- Tokens, Context Windows and Cost Estimation
- LLM Capabilities and Limitations
- Hallucination and Knowledge Cutoff
- Self-Attention and Multi-Head Attention
- Encoder vs Decoder Models
- Positional Encoding
- Prompt Engineering and Structured Output
- Temperature and Top-p Sampling

Task 1 – Models, Tokens and Cost

- Compared GPT, Claude, Llama and Gemini model families.
- Counted tokens for five different text samples using tiktoken.
- Implemented token-based cost estimation.
- Calculated monthly LLM usage cost.
- Compared text sizes with 8K and 128K context windows.
- Recommended models for public customer support and private on-premise applications.

Task 2 – Capabilities and Limitations Lab

- Tested summarisation, classification, extraction, translation and code generation.
- Evaluated model knowledge cutoff.
- Tested hallucination with uncertainty instructions.
- Tested context-length limitations.
- Evaluated arithmetic and logical reasoning.
- Documented five safeguards for business applications.

Task 3 – Transformer Concepts in Code

- Implemented single-head self-attention using NumPy.
- Implemented two-head multi-head attention.
- Applied output projection.
- Implemented sinusoidal positional encoding.
- Visualised positional encoding.
- Tested BERT fill-mask and GPT-2 text generation.
- Explained encoder-only and decoder-only architectures.

Task 4 – Prompt Engineering Toolkit

- Created a golden set of 15 classification tickets.
- Created five resume paragraphs with expected JSON outputs.
- Developed three classification prompt versions.
- Evaluated prompt accuracy at temperature 0.
- Tested chain-of-thought prompting.
- Compared temperature and top-p sampling.
- Extracted structured resume information.
- Validated outputs using Pydantic.
- Compared plain output and JSON mode.
- Improved three deliberately bad prompts.

Prompt Evaluation Results

Prompt Version| Score| Accuracy
V1 – Basic| 9/15| 60%
V2 – Role/Task/Constraints| 12/15| 80%
V3 – Few-shot| 14/15| 93.33%

Technologies Used

- Python
- NumPy
- Matplotlib
- tiktoken
- Hugging Face Transformers
- PyTorch
- Pydantic
- JSON
- Git and GitHub

Conclusion

Successfully completed the Week 4 LLM Fundamentals Assessment through hands-on implementation of model evaluation, token cost estimation, transformer architecture, and prompt engineering techniques.