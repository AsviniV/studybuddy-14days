
from studybuddy.chains import study_chain

# Three topics from Data Engineering
topics = [
    {"level": "college", "topic": "SQL Joins"},
    {"level": "college", "topic": "PySpark"},
    {"level": "college", "topic": "Databricks"}
]

# Run all three topics through the chain
results = study_chain.batch(topics)

# Display results
for topic, result in zip(topics, results):
    print(f"\nTOPIC: {topic['topic']}")
    print("---------------------------")
    print(result)
