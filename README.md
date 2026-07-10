# 🛒 Smart Product Recommendation Agent

A simple AI-powered **Smart Product Recommendation System** built using **CrewAI**, **Python**, and a **locally hosted Llama 3.2 (1B) model via Ollama**.

This project demonstrates how multiple AI agents can collaborate to analyze product information and provide intelligent recommendations in **Hindi**. It was developed as part of my **Master of Computer Applications (MCA) 2nd Semester** project.

---

## 📌 Project Overview

The Smart Product Recommendation Agent helps users choose the best product from a given category by comparing available products based on their **price** and **features**.

The system uses a **multi-agent architecture**, where each AI agent performs a specific task.

---

## 🚀 Features

* Multi-Agent workflow using CrewAI
* Local LLM integration with Ollama
* Product comparison based on price and features
* Personalized product recommendations
* Hindi-language recommendation output
* Easy to extend with real product APIs (Amazon, Flipkart, etc.)

---

## 🛠️ Technologies Used

* Python
* CrewAI
* Ollama
* Llama 3.2 (1B)
* Prompt Engineering

---

## 🤖 AI Agents

### 1. Product Research Agent

Responsibilities:

* Analyze available products
* Compare prices
* Compare product features
* Prepare a comparison report

### 2. Recommendation Agent

Responsibilities:

* Recommend the best overall product
* Suggest a budget option
* Suggest a premium option
* Explain the recommendation in simple Hindi

---

## 📂 Project Structure

```text
smart_product_agent.py
README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/smart-product-agent.git

cd smart-product-agent
```

### Install dependencies

```bash
pip install crewai requests
```

### Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2:1b
```

Start the Ollama server:

```bash
ollama serve
```

---

## ▶️ Run the Project

```bash
python smart_product_agent.py
```

Example Input:

```text
Enter product category (laptop/mobile):

laptop
```

---

## 📊 Sample Output

```text
===== FINAL RECOMMENDATION =====

Best Overall:
HP Victus

Budget Option:
HP Victus

Premium Option:
MacBook Air M2

Reason:
HP Victus provides an excellent balance between price and performance, making it suitable for coding and gaming.
```

---

## 🔮 Future Improvements

* Amazon API integration
* Flipkart API integration
* Real-time product search
* Product rating analysis
* Review summarization
* Web interface using Streamlit
* Voice-based product recommendation
* Multi-language support

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

* Multi-Agent AI Systems
* CrewAI Framework
* Local Large Language Models (LLMs)
* Ollama Integration
* Prompt Engineering
* AI Workflow Design
* Python Development

---

## 👨‍💻 Author

**Rohit Kumar**

Master of Computer Applications (MCA)

Passionate about Artificial Intelligence, Generative AI, Agentic AI, Python Development, and Machine Learning.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support motivates me to build and share more AI projects.
