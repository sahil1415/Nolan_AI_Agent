from rag.unified_retriever import unified_search

# ==========================
# TOOL FUNCTION
# ==========================

def retrieve_recommendations(query):

    results = unified_search(query)

    return results