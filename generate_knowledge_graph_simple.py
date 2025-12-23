import re
import spacy
from pyvis.network import Network
from collections import defaultdict
import streamlit as st

# Try to load spacy model, install if not available
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    st.error("SpaCy English model not found. Please install it by running: python -m spacy download en_core_web_sm")
    st.stop()

def extract_entities_and_relations(text):
    """
    Extract entities and relationships from text using spaCy NLP.
    
    Args:
        text (str): Input text to process
        
    Returns:
        tuple: (entities, relationships)
    """
    doc = nlp(text)
    
    # Extract named entities
    entities = []
    for ent in doc.ents:
        if ent.label_ in ['PERSON', 'ORG', 'GPE', 'PRODUCT', 'EVENT', 'WORK_OF_ART', 'LAW', 'LANGUAGE']:
            entities.append({
                'text': ent.text,
                'label': ent.label_,
                'start': ent.start_char,
                'end': ent.end_char
            })
    
    # Extract relationships based on dependency parsing
    relationships = []
    for token in doc:
        if token.dep_ in ['nsubj', 'dobj', 'pobj'] and token.head.pos_ == 'VERB':
            # Find if subject and object are entities
            subj_ent = None
            obj_ent = None
            
            # Look for subject entity
            for ent in entities:
                if ent['start'] <= token.idx < ent['end']:
                    subj_ent = ent['text']
                    break
            
            # Look for object entity in the verb's children
            for child in token.head.children:
                if child.dep_ in ['dobj', 'pobj']:
                    for ent in entities:
                        if ent['start'] <= child.idx < ent['end']:
                            obj_ent = ent['text']
                            break
            
            if subj_ent and obj_ent and subj_ent != obj_ent:
                relationships.append({
                    'source': subj_ent,
                    'target': obj_ent,
                    'relation': token.head.lemma_
                })
    
    # Add co-occurrence relationships for entities in the same sentence
    sentences = list(doc.sents)
    for sent in sentences:
        sent_entities = []
        for ent in entities:
            if sent.start_char <= ent['start'] < sent.end_char:
                sent_entities.append(ent['text'])
        
        # Create relationships between entities in the same sentence
        for i, ent1 in enumerate(sent_entities):
            for ent2 in sent_entities[i+1:]:
                if ent1 != ent2:
                    relationships.append({
                        'source': ent1,
                        'target': ent2,
                        'relation': 'co-occurs'
                    })
    
    return entities, relationships

def create_knowledge_graph(entities, relationships):
    """
    Create a PyVis network graph from entities and relationships.
    
    Args:
        entities (list): List of entity dictionaries
        relationships (list): List of relationship dictionaries
        
    Returns:
        Network: PyVis network object
    """
    # Create network
    net = Network(height="1200px", width="100%", directed=True,
                  notebook=False, bgcolor="#222222", font_color="white", 
                  filter_menu=True, cdn_resources='remote')
    
    # Add nodes (entities)
    entity_texts = set()
    for ent in entities:
        if ent['text'] not in entity_texts:
            entity_texts.add(ent['text'])
            # Color nodes by entity type
            color_map = {
                'PERSON': '#ff9999',
                'ORG': '#66b3ff',
                'GPE': '#99ff99',
                'PRODUCT': '#ffcc99',
                'EVENT': '#ff99cc',
                'WORK_OF_ART': '#c2c2f0',
                'LAW': '#ffb3e6',
                'LANGUAGE': '#c4e17f'
            }
            color = color_map.get(ent['label'], '#ffffff')
            
            net.add_node(ent['text'], 
                        label=ent['text'], 
                        title=f"Type: {ent['label']}", 
                        color=color,
                        size=20)
    
    # Add edges (relationships)
    added_edges = set()
    for rel in relationships:
        edge_key = (rel['source'], rel['target'], rel['relation'])
        if edge_key not in added_edges and rel['source'] in entity_texts and rel['target'] in entity_texts:
            added_edges.add(edge_key)
            net.add_edge(rel['source'], rel['target'], 
                        label=rel['relation'], 
                        title=f"{rel['source']} -> {rel['relation']} -> {rel['target']}")
    
    # Configure physics
    net.set_options("""
    {
        "physics": {
            "forceAtlas2Based": {
                "gravitationalConstant": -50,
                "centralGravity": 0.01,
                "springLength": 100,
                "springConstant": 0.08
            },
            "minVelocity": 0.75,
            "solver": "forceAtlas2Based"
        }
    }
    """)
    
    return net

def generate_knowledge_graph(text):
    """
    Main function to generate knowledge graph from text.
    
    Args:
        text (str): Input text
        
    Returns:
        Network: PyVis network object
    """
    try:
        # Extract entities and relationships
        entities, relationships = extract_entities_and_relations(text)
        
        if not entities:
            raise Exception("No entities found in the text. Try providing text with more named entities (people, organizations, places, etc.)")
        
        # Create and return the graph
        net = create_knowledge_graph(entities, relationships)
        return net
        
    except Exception as e:
        raise Exception(f"Error generating knowledge graph: {str(e)}")