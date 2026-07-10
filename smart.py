import os
import requests
from crewai import Agent, Task, Crew, Process, LLM

# ---------------- API KEY ----------------

# For OpenAI API (replace with your key)
os.environ["OPENAI_API_KEY"] = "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"

llm = LLM(
    model="nvidia_nim/meta/llama-3.1-70b-instruct",
    api_key="nvapi-wA72xTy9eQNVt6Ls0ErMKNFWiYvM7B4-dSfvlU18QqU41mtHqqpgcwONKak7BylKnvapi-your_api_key_here",
    base_url="https://integrate.api.nvidia.com/v1"
)

# ---------------- PRODUCT SEARCH FUNCTION ----------------

def get_latest_products(query):
    """
    Simulated latest 2026 products
    Later you can replace this with Amazon/Flipkart API
    """

    products = {
        "laptop": [
            {
                "name": "ASUS ROG Zephyrus G16 (2026)",
                "price": "₹1,45,000",
                "feature": "Best AI + Gaming"
            },
            {
                "name": "MacBook Air M5 (2026)",
                "price": "₹1,20,000",
                "feature": "Best Battery + Performance"
            },
            {
                "name": "HP Omen Transcend 16",
                "price": "₹1,10,000",
                "feature": "Coding + Gaming"
            }
        ],

        "mobile": [
            {
                "name": "Samsung Galaxy S26 Ultra",
                "price": "₹1,25,000",
                "feature": "Best Camera"
            },
            {
                "name": "iPhone 18 Pro Max",
                "price": "₹1,50,000",
                "feature": "Premium Experience"
            },
            {
                "name": "OnePlus 14",
                "price": "₹70,000",
                "feature": "Gaming + Fast Charging"
            }
        ]
    }

    query = query.lower()

    if "laptop" in query:
        return products["laptop"]

    elif "mobile" in query or "phone" in query:
        return products["mobile"]

    return "No product found"


# ---------------- USER INPUT ----------------

user_prompt = input(
    "Ask Product Query (Example: Which laptop is latest in 2026?): "
)

product_data = get_latest_products(user_prompt)

# ---------------- AGENTS ----------------

research_agent = Agent(
    role="Product Research Expert",
    goal="Research latest products of 2026",
    backstory="You are an expert product researcher for latest gadgets",
    llm=llm,
    verbose=True,
)

writer_agent = Agent(
    role="Recommendation Writer",
    goal="Give best recommendation in Hindi",
    backstory="You explain products in simple Hindi",
    llm=llm,
    verbose=True,
)

# ---------------- TASKS ----------------

task1 = Task(
    description=f"""
    User asked:
    {user_prompt}

    Latest Product Data:
    {product_data}

    Compare latest 2026 products.
    Tell:
    - Which is latest
    - Best overall
    - Budget option
    - Premium option
    - Why to buy
    """,
    expected_output="Detailed product analysis",
    agent=research_agent
)

task2 = Task(
    description="""
    Convert final recommendation into simple Hindi.

    Rules:
    - Hindi only
    - Short and easy explanation
    - Mention best product
    - Mention reason
    """,
    expected_output="Hindi recommendation",
    agent=writer_agent
)

# ---------------- CREW ----------------

crew = Crew(
    agents=[research_agent, writer_agent],
    tasks=[task1, task2],
    process=Process.sequential,
    verbose=True
)

# ---------------- RUN ----------------

result = crew.kickoff()

print("\n===== FINAL PRODUCT RECOMMENDATION =====\n")
print(result)