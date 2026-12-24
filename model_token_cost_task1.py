import tiktoken


# TASK 1: MODELS, TOKENS AND COST

# 1. MODEL COMPARISON

models = [
    {
        "Model": "GPT",
        "Owner": "OpenAI",
        "Weights": "Closed",
        "Context Window": "Model dependent; up to 1M+",
        "Strengths": "Reasoning, coding, instruction following"
    },
    {
        "Model": "Claude",
        "Owner": "Anthropic",
        "Weights": "Closed",
        "Context Window": "Model dependent; up to 1M",
        "Strengths": "Writing, coding, long documents"
    },
    {
        "Model": "Llama",
        "Owner": "Meta",
        "Weights": "Open weights",
        "Context Window": "Varies by model version",
        "Strengths": "Self-hosting, customization, privacy"
    },
    {
        "Model": "Gemini",
        "Owner": "Google",
        "Weights": "Closed",
        "Context Window": "Model dependent; up to 1M",
        "Strengths": "Multimodal tasks, reasoning, long context"
    }
]

print("\n========== MODEL COMPARISON ==========")

for model in models:
    print("\n", model)


# Official sources for model comparison:
sources = [
    "https://developers.openai.com/api/docs/models",
    "https://docs.anthropic.com/en/docs/about-claude/models/overview",
    "https://www.llama.com/models/",
    "https://ai.google.dev/gemini-api/docs/models"
]

print("\nOfficial Model Sources:")
for source in sources:
    print(source)

# 2. TOKEN COUNTING FOR FIVE TEXTS


# GPT tokenizer
encoding = tiktoken.get_encoding("o200k_base")

texts = {
    "Sentence": """
    Artificial intelligence helps businesses automate daily tasks.
    """,


    "Paragraph": """
    Large Language Models are advanced artificial intelligence
    systems trained on large amounts of text data. They can understand
    natural language, generate responses, summarize documents and
    assist users with different tasks.
    """,

    "Page": """
    Artificial intelligence is transforming modern businesses.
    Large Language Models are used in customer support, document
    processing, content generation and data analysis.

    Tokenization is an important process in language models.
    A tokenizer divides text into smaller units called tokens.
    These tokens may represent words, parts of words or characters.

    Different models use different tokenization methods.
    Therefore, token counts may vary between model families.
    Context windows define how much information a model can
    process in one request. A larger context window allows
    the model to handle longer documents and conversations.

    Businesses should evaluate model performance, token usage,
    response quality and pricing before selecting a model.
    """,

    "JSON": """
    {
        "name": "John",
        "skills": ["Python", "SQL", "Machine Learning"],
        "experience": 2,
        "role": "Data Engineer",
        "location": "Chennai"
    }
    """,

    "Tamil Sentence": """
    செயற்கை நுண்ணறிவு தொழில்நுட்பம்
    இன்றைய உலகில் மிகவும் பயனுள்ளதாக உள்ளது.
    """
}


print("\n========== TOKEN COUNT TABLE ==========")

token_results = []

for name, text in texts.items():

    tokens = encoding.encode(text)

    token_count = len(tokens)

    words = len(text.split())

    words_per_token = (
        words / token_count if token_count > 0 else 0
    )

    result = {
        "Text": name,
        "Words": words,
        "Tokens": token_count,
        "Words per Token": round(words_per_token, 3)
    }

    token_results.append(result)

    print("\n", result)



# 3. COST ESTIMATION FUNCTION


def estimate_cost(input_tokens, output_tokens, price_in, price_out):

    input_cost = (input_tokens / 1_000_000) * price_in

    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return round(total_cost, 4)


# Example prices in USD per 1 million tokens.
# Update these values using the selected model's
# official API pricing.

PRICE_IN = 0.10
PRICE_OUT = 0.50

print("\n========== COST CALCULATION ==========")

daily_chats = 1000

input_per_chat = 1500

output_per_chat = 400

days_per_month = 30

monthly_input = (
    daily_chats * input_per_chat * days_per_month
)

monthly_output = (
    daily_chats * output_per_chat * days_per_month
)

monthly_cost = estimate_cost(
    monthly_input,
    monthly_output,
    PRICE_IN,
    PRICE_OUT
)

print("Daily Chats:", daily_chats)

print("Input Tokens Per Chat:", input_per_chat)

print("Output Tokens Per Chat:", output_per_chat)

print("Monthly Input Tokens:", monthly_input)

print("Monthly Output Tokens:", monthly_output)

print("Input Price per 1M Tokens: $", PRICE_IN)

print("Output Price per 1M Tokens: $", PRICE_OUT)

print("Estimated Monthly Cost: $", monthly_cost)



# 4. CONTEXT WINDOW CHECK

print("\n========== CONTEXT WINDOW CHECK ==========")

for name, text in texts.items():

    token_count = len(encoding.encode(text))

    fits_8k = token_count <= 8000

    fits_128k = token_count <= 128000

    print("\nText:", name)

    print("Token Count:", token_count)

    print("Fits in 8K Context:", fits_8k)

    print("Fits in 128K Context:", fits_128k)



# 5. MODEL RECOMMENDATIONS


print("\n========== MODEL RECOMMENDATIONS ==========")

print("""
1. PUBLIC CUSTOMER SUPPORT BOT:

GPT is recommended because it provides strong
instruction following, reasoning and reliable
API integration capabilities.

2. PRIVATE ON-PREMISE TOOL:

Llama is recommended because its open weights
allow organizations to self-host and customize
the model. This provides greater control over
private data and deployment.
""")



# 6. FINAL SUMMARY


print("\n========== TASK 1 FINAL SUMMARY ==========")

print("Model Comparison: Completed")

print("Token Counting: Completed")

print("Cost Estimation: Completed")

print("Context Window Analysis: Completed")

print("Model Recommendations: Completed")

print("\nTASK 1 EXECUTION COMPLETED SUCCESSFULLY!")