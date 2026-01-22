"""
Command Matcher using TF-IDF and Cosine Similarity
A simple offline solution for matching natural language queries to commands
"""

import re
from collections import Counter
import math
from commands_kb import get_all_training_data


class CommandMatcher:
    def __init__(self, confidence_threshold=0.2):
        """
        Initialize the command matcher
        
        Args:
            confidence_threshold: Minimum similarity score to return a match (0-1)
        """
        self.confidence_threshold = confidence_threshold
        self.training_data = get_all_training_data()
        self.descriptions = [desc for desc, _ in self.training_data]
        self.commands = [cmd for _, cmd in self.training_data]
        
        # Build vocabulary and compute IDF
        self.vocabulary = set()
        self.doc_freq = Counter()
        self.tokenized_docs = []
        
        for desc in self.descriptions:
            tokens = self._tokenize(desc)
            self.tokenized_docs.append(tokens)
            unique_tokens = set(tokens)
            self.vocabulary.update(unique_tokens)
            for token in unique_tokens:
                self.doc_freq[token] += 1
        
        # Compute IDF values
        num_docs = len(self.descriptions)
        self.idf = {}
        for token in self.vocabulary:
            self.idf[token] = math.log(num_docs / self.doc_freq[token])
        
        # Pre-compute TF-IDF vectors for all training descriptions
        self.tfidf_vectors = []
        for tokens in self.tokenized_docs:
            self.tfidf_vectors.append(self._compute_tfidf(tokens))
        
        print(f"✓ Loaded {len(self.training_data)} training examples")
        print(f"✓ Vocabulary size: {len(self.vocabulary)}")
        print(f"✓ Confidence threshold: {self.confidence_threshold}\n")
    
    def _tokenize(self, text):
        """Tokenize and normalize text"""
        # Convert to lowercase and extract words
        text = text.lower()
        # Keep alphanumeric and common punctuation
        tokens = re.findall(r'\b\w+\b', text)
        return tokens
    
    def _compute_tfidf(self, tokens):
        """Compute TF-IDF vector for tokenized text"""
        # Compute term frequency
        tf = Counter(tokens)
        total_terms = len(tokens)
        
        # Compute TF-IDF
        tfidf = {}
        for token, count in tf.items():
            tf_value = count / total_terms if total_terms > 0 else 0
            idf_value = self.idf.get(token, 0)
            tfidf[token] = tf_value * idf_value
        
        return tfidf
    
    def _cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two TF-IDF vectors"""
        # Get all unique tokens
        all_tokens = set(vec1.keys()) | set(vec2.keys())
        
        # Compute dot product and magnitudes
        dot_product = sum(vec1.get(token, 0) * vec2.get(token, 0) for token in all_tokens)
        mag1 = math.sqrt(sum(v * v for v in vec1.values()))
        mag2 = math.sqrt(sum(v * v for v in vec2.values()))
        
        # Return cosine similarity
        if mag1 == 0 or mag2 == 0:
            return 0.0
        return dot_product / (mag1 * mag2)
    
    def find_command(self, query):
        """
        Find the best matching command for a natural language query
        
        Args:
            query: Natural language question/request
            
        Returns:
            dict with 'command', 'confidence', and 'matched_description' or None
        """
        # Tokenize query
        query_tokens = self._tokenize(query)
        
        # Handle unknown tokens (not in training vocabulary)
        # Assign them a default IDF value
        for token in query_tokens:
            if token not in self.idf:
                self.idf[token] = math.log(len(self.descriptions))
        
        # Compute TF-IDF for query
        query_vector = self._compute_tfidf(query_tokens)
        
        # Calculate similarity with all training descriptions
        similarities = []
        for tfidf_vec in self.tfidf_vectors:
            sim = self._cosine_similarity(query_vector, tfidf_vec)
            similarities.append(sim)
        
        # Get the best match
        best_idx = similarities.index(max(similarities))
        best_score = similarities[best_idx]
        
        # Return result if above threshold
        if best_score >= self.confidence_threshold:
            return {
                'command': self.commands[best_idx],
                'confidence': best_score,
                'matched_description': self.descriptions[best_idx]
            }
        else:
            return None
    
    def find_top_n_commands(self, query, n=3):
        """
        Find top N matching commands
        
        Args:
            query: Natural language question/request
            n: Number of top matches to return
            
        Returns:
            List of dicts with 'command', 'confidence', and 'matched_description'
        """
        # Tokenize query
        query_tokens = self._tokenize(query)
        
        # Handle unknown tokens
        for token in query_tokens:
            if token not in self.idf:
                self.idf[token] = math.log(len(self.descriptions))
        
        # Compute TF-IDF for query
        query_vector = self._compute_tfidf(query_tokens)
        
        # Calculate similarity with all training descriptions
        similarities = []
        for tfidf_vec in self.tfidf_vectors:
            sim = self._cosine_similarity(query_vector, tfidf_vec)
            similarities.append(sim)
        
        # Get top N indices
        indexed_sims = list(enumerate(similarities))
        indexed_sims.sort(key=lambda x: x[1], reverse=True)
        top_indices = indexed_sims[:n]
        
        results = []
        for idx, score in top_indices:
            if score >= self.confidence_threshold:
                results.append({
                    'command': self.commands[idx],
                    'confidence': score,
                    'matched_description': self.descriptions[idx]
                })
        
        return results


def main():
    """
    Main console application
    """
    print("=" * 70)
    print("  COMMAND MATCHER - TF-IDF Based (No API Required)")
    print("=" * 70)
    print()
    
    # Initialize matcher
    matcher = CommandMatcher(confidence_threshold=0.2)
    
    print("Type your query (or 'quit'/'exit' to close):")
    print("-" * 70)
    
    while True:
        # Get user input
        query = input("\n🔍 Query: ").strip()
        
        # Check for exit
        if query.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not query:
            continue
        
        # Find matching command
        result = matcher.find_command(query)
        
        if result:
            print(f"\n✓ Match Found!")
            print(f"  Command:    {result['command']}")
            print(f"  Confidence: {result['confidence']:.2%}")
            print(f"  Matched:    '{result['matched_description']}'")
            
            # Show top 3 alternatives if confidence is not very high
            if result['confidence'] < 0.7:
                print(f"\n  📋 Other possibilities:")
                top_matches = matcher.find_top_n_commands(query, n=3)
                for i, match in enumerate(top_matches[1:], 1):  # Skip first (already shown)
                    print(f"     {i}. {match['command']} ({match['confidence']:.2%})")
        else:
            print(f"\n✗ No matching command found (try rephrasing)")
            print(f"  Available commands:")
            from commands_kb import COMMAND_KNOWLEDGE_BASE
            for cmd in COMMAND_KNOWLEDGE_BASE.keys():
                print(f"    • {cmd}")


if __name__ == "__main__":
    main()
