import os
import requests
from crewai import Agent, Task, Crew, Process, LLM

# ---------------- API KEY ----------------

os.environ["OPENAI_API_KEY"] = "local"

# ---------------- LLM ----------------

llm = LLM(
    model="ollama/llama3.2:1b",
    base_url="http://localhost:11434"
)

# ---------------- PRODUCT FUNCTION ----------------

def get_products(product_name):
    """
    Dummy product database
    You can later replace this with Amazon/Flipkart API
    """

    products = {
        "laptop": [
            {
                "name": "HP Victus",
                "price": "₹65,000",
                "feature": "Gaming + Coding"
            },
            {
                "name": "ASUS TUF",
                "price": "₹72,000",
                "feature": "Best Performance"
            },
            {
                "name": "MacBook Air M2",
                "price": "₹95,000",
                "feature": "Best Battery"
            }
        ],

        "mobile": [
            {
                "name": "iPhone 15",
                "price": "₹70,000",
                "feature": "Camera Best"
            },
            {
                "name": "Samsung S24",
                "price": "₹68,000",
                "feature": "Performance"
            },
            {
                "name": "OnePlus 12",
                "price": "₹58,000",
                "feature": "Gaming"
            }
        ]
    }

    return products.get(product_name.lower(), "No product found")


# ---------------- AGENTS ----------------

research_agent = Agent(
    role="Product Researcher",
    goal="Find best products",
    backstory="You are expert in product comparison",
    llm=llm,
    verbose=True
)

recommend_agent = Agent(
    role="Recommendation Expert",
    goal="Recommend best product",
    backstory="You suggest smart products based on need",
    llm=llm,
    verbose=True
)

# ---------------- USER INPUT ----------------

product = input("Enter product category (laptop/mobile): ")

# ---------------- TASKS ----------------

task1 = Task(
    description=f"""
    Find top products for {product}.

    Product data:
    {get_products(product)}

    Compare products with price and features.
    """,
    expected_output="Product comparison list",
    agent=research_agent
)

task2 = Task(
    description="""
    Recommend best product in simple Hindi.

    Include:
    1. Best overall
    2. Budget option
    3. Premium option
    4. Reason for recommendation

    Keep response in Hindi only.
    """,
    expected_output="Hindi Recommendation",
    agent=recommend_agent
)

# ---------------- CREW ----------------

crew = Crew(
    agents=[research_agent, recommend_agent],
    tasks=[task1, task2],
    process=Process.sequential,
    verbose=True
)

# ---------------- RUN ----------------

result = crew.kickoff()

print("\n")
print("===== FINAL RECOMMENDATION =====")
print(result)