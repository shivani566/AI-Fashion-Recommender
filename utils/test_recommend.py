from utils.recommend import recommend

output = recommend(
    image_path="data/tops/top4.jpg",
    input_category="tops",
    top_k=3
)

print("\nCOLOR ANALYSIS:")
print(output["color_analysis"])

print("\nLLM PROMPT (Explanation Input):")
print(output["llm_prompt"])

print("\nRECOMMENDATIONS:")
for idx, r in enumerate(output["recommendations"], start=1):
    print(f"{idx}. {r}")

print("\nFINAL EXPLANATION:\n")
print(output["explanation"])

