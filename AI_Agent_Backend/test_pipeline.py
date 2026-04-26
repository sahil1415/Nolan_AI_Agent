from agent.recommendation_pipeline import (
    generate_recommendations
)

query = "I feel lonely and want a slow sci-fi movie"

results = generate_recommendations(query)

print(results)