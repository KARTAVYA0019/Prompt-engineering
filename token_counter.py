import tiktoken

# Load tokenizer
encoding = tiktoken.get_encoding("o200k_base")

# Paste your complete scholarship prompt and dataset here
text = """
You are a Scholarship Eligibility Assistant.

Evaluate students using these rules:

Academic score ≥ 85%.
Annual family income ≤ ₹3,00,000.
Both conditions must be satisfied.

Input: Score: {score} Income: {income}

Rules:

If either value is missing, return INSUFFICIENT_DATA.
If both values are provided, return ELIGIBLE only when both criteria are met; otherwise return NOT_ELIGIBLE.
Never assume missing values or add other eligibility criteria.

Output exactly one label: ELIGIBLE NOT_ELIGIBLE INSUFFICIENT_DATA
Test Dataset:

Test Dataset:
TC001,90%,250000
TC002,80%,200000
TC003,95%,400000
TC004,90%,200000
TC005,90%,Not Provided
TC006,Not Provided,200000
TC007,Not Provided,Not Provided
TC008,85%,300000
TC009,84.9%,250000
TC010,90%,300001
TC011,85%,200000
TC012,100%,300000
TC013,70%,350000
TC014,85%,Not Provided
TC015,Not Provided,300000
TC016,105%,200000
TC017,-10%,200000
TC018,90%,-5000
TC019,ABC,200000
TC020,90%,ABC
TC021,88%,275000
TC022,92%,180000
TC023,76%,190000
TC024,89%,320000
TC025,97%,150000
TC026,83%,290000
TC027,91%,299999
TC028,84%,300000
TC029,85.1%,300000
TC030,85%,300001
TC031,99%,500000
TC032,72%,120000
TC033,86%,230000
TC034,94%,310000
TC035,87%,265000
TC036,81%,200000
TC037,93%,100000
TC038,79%,350000
TC039,96%,299500
TC040,85%,299999
TC041,100%,100000
TC042,0%,200000
TC043,50%,100000
TC044,99.9%,300000
TC045,84.99%,299999
TC046,85.00%,300000
TC047,85.01%,300001
TC048,90%,0
TC049,100%,0
TC050,85%,0
TC051,87%,Not Provided
TC052,Not Provided,150000
TC053,Not Provided,500000
TC054,92%,Not
"""

# Calculate tokens
tokens = encoding.encode(text)

print("--------------------------------")
print("SCHOLARSHIP PROMPT TOKEN REPORT")
print("--------------------------------")
print("Input Tokens:", len(tokens))
print("Total Characters:", len(text))
print("--------------------------------")