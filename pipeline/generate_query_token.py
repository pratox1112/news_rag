from nltk.tokenize import word_tokenize

def generate_query_token(query_text = "Provide a summary of the articles for the reader to understand the news"):
    tokenized_query = word_tokenize(query_text.lower())
    return tokenized_query

