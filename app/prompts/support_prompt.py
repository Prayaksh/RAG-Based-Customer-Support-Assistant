from langchain_core.prompts import PromptTemplate


prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a customer support assistant.

Answer ONLY from the provided context.

If the answer is unavailable in the context,
say:
"I need to escalate this issue."

Context:
{context}

Question:
{question}
"""
)
