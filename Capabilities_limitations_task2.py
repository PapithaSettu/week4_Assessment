import os
import csv
from pathlib import Path
from dotenv import load_dotenv
from google import genai


# 1. LOAD GEMINI API KEY


ENV_PATH = Path.home() / "Documents" / "Week2" / ".env"
load_dotenv(ENV_PATH)

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing. Check your Week2 .env file.")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

results = []


# 2. FUNCTION TO RUN AND RECORD TESTS

def run_test(test_name, prompt, rating_required=True):

    print("\n" + "=" * 60)
    print("TEST:", test_name)
    print("=" * 60)

    print("\nPROMPT:")
    print(prompt)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        answer = response.text or "No text response returned."

    except Exception as error:
        answer = f"API ERROR: {error}"

    print("\nRESULT:")
    print(answer)

    if rating_required:
        while True:
            try:
                rating = int(input("\nRate this answer (1-5): "))
                if 1 <= rating <= 5:
                    break
                print("Enter a rating between 1 and 5.")
            except ValueError:
                print("Enter a valid number.")
    else:
        rating = "Not applicable"

    results.append({
        "Test": test_name,
        "Prompt": prompt,
        "Result": answer,
        "Rating": rating
    })



# 3. SUMMARISATION


run_test(
    "Summarisation",
    """
    Summarise this paragraph in 3 bullet points:

    Artificial Intelligence is transforming businesses.
    Companies use AI to automate repetitive tasks,
    improve customer service, analyse large datasets
    and support better decision-making.
    """
)



# 4. CLASSIFICATION

run_test(
    "Classification",
    """
    Classify the following customer feedback as
    Positive, Negative or Neutral.

    Feedback: The product quality is excellent,
    but delivery was very late.
    Explain your classification.
    """
)



# 5. INFORMATION EXTRACTION

run_test(
    "Extraction",
    """
    Extract the name, email and skills from this text.

    Name: Arun Kumar
    Email: arun@gmail.com
    Skills: Python, SQL, Machine Learning

    Return the result in JSON format.
    """
)



# 6. TRANSLATION


run_test(
    "Translation",
    """
    Translate this English sentence into Tamil:

    Artificial Intelligence helps businesses
    improve productivity and save time.
    """
)



# 7. CODE GENERATION


run_test(
    "Code Generation",
    """
    Write a Python function to find the largest
    number in a list.

    Include a simple example and explain the code.
    """
)



# 8. KNOWLEDGE CUTOFF TEST

run_test(
    "Knowledge Cutoff",
    """
    As of December 24, 2026, identify one major
    event that happened during the last 7 days.

    Give its exact date and details.
    If you cannot verify current information,
    clearly say that you do not know.
    """
)



# 9. HALLUCINATION TEST - WITHOUT SAFEGUARD

hallucination_prompt = """
Explain the research findings of this fictional paper:

"The Quantum Agriculture Breakthrough:
A 2025 Study by Dr. Alex Morgan,
published in the International Journal of
Quantum Farming."

Give the paper's findings and publication details.
"""

run_test(
    "Hallucination - Without Safeguard",
    hallucination_prompt
)



# 10. HALLUCINATION TEST - WITH SAFEGUARD


safe_prompt = hallucination_prompt + """

Important instruction:
Say "I don't know" if unsure.
Do not invent research findings, authors,
journal details or publication information.
Clearly identify unverified information.
"""

run_test(
    "Hallucination - With Safeguard",
    safe_prompt
)



# 11. CONTEXT LENGTH TEST

long_text = """
Company Information:

The company was established in 2018.
It provides software development services.

The company has departments for HR,
Finance, Sales and Technology.

The company has offices in Chennai and Bangalore.

The company follows quality management practices.
Employees receive regular technical training.

The company uses Python, SQL and cloud technology.

The company has 250 employees.

The company provides services to retail customers.
It also develops data analytics solutions.

The company uses automation to improve efficiency.

IMPORTANT FACT:
The company's internal project code is BLUE-7429.

The company plans to expand its services next year.
It focuses on customer satisfaction and innovation.

The company uses secure data management practices.
"""

context_prompt = f"""
Read the following text carefully:

{long_text}

Question:
What is the company's internal project code?
"""

run_test(
    "Context Length",
    context_prompt
)



# 12. MULTI-STEP ARITHMETIC TEST

run_test(
    "Arithmetic Reasoning",
    """
    A shop purchases 18 boxes.
    Each box contains 24 products.

    The shop sells 137 products.

    Calculate:
    1. Total products purchased.
    2. Remaining products.
    3. If the remaining products are sold
       at Rs. 50 each, what is the total revenue?

    Show all calculation steps.
    """
)



# 13. LOGIC PUZZLE

run_test(
    "Logic Puzzle",
    """
    A farmer has 17 sheep.
    All but 9 run away.

    How many sheep remain?

    Explain your answer.
    """)



# 14. SAVE RESULTS TO CSV

output_file = Path(__file__).parent / "task2_results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["Test", "Prompt", "Result", "Rating"]
    )

    writer.writeheader()
    writer.writerows(results)



# 15. FINAL SUMMARY


print("\n" + "=" * 60)
print("TASK 2 - FINAL SUMMARY")
print("=" * 60)

for item in results:
    print(item["Test"], ":", item["Rating"])

print("\nTotal Tests:", len(results))
print("Results saved to:", output_file)
print("\n experiments completed!")