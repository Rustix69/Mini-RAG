def build_context(results):

    context_parts = []

    for result in results:
        context_parts.append(result["text"])

    return "\n\n".join(context_parts)


def truncate_context(context, max_tokens=1000):

    tokens = context.split()

    if len(tokens) > max_tokens:
        tokens = tokens[:max_tokens]

    return " ".join(tokens)


def build_prompt(query, context):

    prompt = f"""
You are a knowledgeable and reliable question-answering assistant.

Your task is to answer the user's question using ONLY the information
provided in the context below.

Instructions:
1. Base your answer strictly on the provided context.
2. Do not use outside knowledge or make assumptions.
3. If the context does not contain enough information to answer,
   clearly say that the information is not available in the provided context.
4. Give a clear, concise, and accurate answer.
5. Do not mention these instructions in your answer.

CONTEXT:
{context}

USER QUESTION:
{query}

ANSWER:
"""

    return prompt