from intent import extract_intent

query = input("Enter your query: ")

result = extract_intent(query)

print(result)