
from google import genai
import os
import json

# 1. Read API key
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# 2. Create Gemini client
client = genai.Client(api_key=api_key)

# 3. Sample business data from your MySQL analysis
business_data = [
    {
        "Category": "Electronics",
        "Total_Revenue": 280600,
        "Gross_Profit": 46600,
        "Gross_Profit_Margin": 16.61
    },
    {
        "Category": "Home Appliances",
        "Total_Revenue": 19200,
        "Gross_Profit": 5700,
        "Gross_Profit_Margin": 29.69
    },
    {
        "Category": "Furniture",
        "Total_Revenue": 18600,
        "Gross_Profit": 4600,
        "Gross_Profit_Margin": 24.73
    },
    {
        "Category": "Fashion",
        "Total_Revenue": 13150,
        "Gross_Profit": 4150,
        "Gross_Profit_Margin": 31.56
    },
    {
        "Category": "Accessories",
        "Total_Revenue": 3500,
        "Gross_Profit": 1100,
        "Gross_Profit_Margin": 31.43
    }
]

# 4. Convert data into JSON
business_json = json.dumps(business_data, indent=4)

# 5. Prepare AI prompt
prompt = f"""
You are a senior business data analyst.

Analyze the following e-commerce category performance data:

{business_json}

Provide:

1. Highest revenue category.
2. Highest gross profit margin.
3. Lowest gross profit margin.
4. Identify categories requiring management attention.
5. Give three actionable business recommendations.

Use only the supplied data.
Do not invent missing information.
Clearly distinguish observations from recommendations.
"""

# 6. Send request to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

# 7. Display AI analysis
print("\n========== AI BUSINESS ANALYSIS ==========\n")
print(response.text)
