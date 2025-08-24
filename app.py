from transformers import pipeline

qa = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

context = "LangChain and Hugging Face are popular frameworks for building LLM applications."
question = "Which frameworks are mentioned for LLM apps?"

print(qa(question=question, context=context))
