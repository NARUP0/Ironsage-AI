# Local RAG Knowledge Corpus
FITNESS_KNOWLEDGE_CORPUS = [
    {
        "id": "hydration_01",
        "category": "hydration",
        "title": "Daily Water Intake Standards",
        "content": (
            "Adequate hydration is critical for metabolic efficiency, joint lubrication, and strength performance. "
            "Athletes should target roughly 35-40ml of fluid per kilogram of body weight daily, plus an additional "
            "500-1000ml per hour of intensive exercise, depending on sweat rate and temperature."
        )
    },
    {
        "id": "hypertrophy_01",
        "category": "training",
        "title": "Muscle Hypertrophy Training Principles",
        "content": (
            "Muscle hypertrophy requires mechanical tension, muscle damage, and metabolic stress. "
            "Aim for 10-20 working sets per muscle group weekly. Keep the rep ranges between 6-12 repetitions "
            "at an intensity of 70-85% of 1-Rep-Max (1RM), ensuring you train close to failure (RPE 7-9)."
        )
    },
    {
        "id": "recovery_01",
        "category": "recovery",
        "title": "Optimizing Recovery and Sleep",
        "content": (
            "Muscle tissue repair and growth hormone secretion occur primarily during non-rapid eye movement (NREM) "
            "deep sleep. Standard athletic recovery requires 7 to 9 hours of sleep. Chronic sleep deprivation (< 6 hours) "
            "reduces protein synthesis rates and raises circulating cortisol levels, promoting muscle degradation."
        )
    },
    {
        "id": "protein_01",
        "category": "nutrition",
        "title": "Protein Digestibility and Absorption",
        "content": (
            "Not all proteins are absorbed equally. Animal sources (whey, beef, eggs) score high on the DIAAS (Digestible "
            "Indispensable Amino Acid Score) and contain high concentrations of leucine, which initiates muscle protein synthesis. "
            "Plant-based athletes should combine sources (e.g., grains + legumes) to secure a complete amino acid profile."
        )
    },
    {
        "id": "fat_loss_01",
        "category": "nutrition",
        "title": "Energy Balance and Fat Oxidation",
        "content": (
            "Fat loss is governed by the first law of thermodynamics. To oxidize fatty acids, you must reside in a "
            "net caloric deficit. A mild, controlled deficit of 10-20% below your Maintenance Calories (TDEE) is ideal "
            "to prevent metabolic adaptation and muscle catabolism."
        )
    }
]


def retrieve_relevant_context(query, top_n=2):
    """
    Local RAG retrieval engine.
    Computes a token-overlap similarity score to return the most relevant context articles.
    
    :param query: str, user's query
    :param top_n: int, number of context documents to return
    :return: list of dicts, selected corpus documents
    """
    if not query or not isinstance(query, str):
        return []
        
    query_tokens = set(query.lower().split())
    scored_docs = []
    
    for doc in FITNESS_KNOWLEDGE_CORPUS:
        # Match tokens in title, category, and content
        doc_tokens = set((doc['title'] + " " + doc['category'] + " " + doc['content']).lower().split())
        overlap = len(query_tokens.intersection(doc_tokens))
        
        if overlap > 0:
            scored_docs.append((overlap, doc))
            
    # Sort docs by highest overlap score
    scored_docs.sort(key=lambda x: x[0], reverse=True)
    
    # Return top N documents
    return [doc for score, doc in scored_docs[:top_n]]
