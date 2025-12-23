from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_core.documents import Document
from langchain_huggingface import HuggingFacePipeline
from pyvis.network import Network
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

import os
import asyncio


# Initialize Hugging Face model
# Using a free, open-source model that works well for text generation
model_name = "microsoft/DialoGPT-medium"  # You can also try "gpt2" or "microsoft/DialoGPT-large"

try:
    # Create the pipeline for text generation
    hf_pipeline = pipeline(
        "text-generation",
        model=model_name,
        tokenizer=model_name,
        max_length=512,
        temperature=0.1,
        do_sample=True,
        device=-1  # Use CPU (-1) or GPU (0) if available
    )
    
    # Create LangChain wrapper
    llm = HuggingFacePipeline(pipeline=hf_pipeline)
    print(f"Successfully loaded model: {model_name}")
    
except Exception as e:
    print(f"Error loading model {model_name}: {e}")
    # Fallback to a simpler model
    print("Falling back to GPT-2...")
    hf_pipeline = pipeline(
        "text-generation",
        model="gpt2",
        tokenizer="gpt2",
        max_length=256,
        temperature=0.1,
        do_sample=True,
        device=-1
    )
    llm = HuggingFacePipeline(pipeline=hf_pipeline)

graph_transformer = LLMGraphTransformer(llm=llm)


# Extract graph data from input text
async def extract_graph_data(text):
    """
    Asynchronously extracts graph data from input text using a graph transformer.

    Args:
        text (str): Input text to be processed into graph format.

    Returns:
        list: A list of GraphDocument objects containing nodes and relationships.
    """
    documents = [Document(page_content=text)]
    graph_documents = await graph_transformer.aconvert_to_graph_documents(documents)
    return graph_documents


def visualize_graph(graph_documents):
    """
    Visualizes a knowledge graph using PyVis based on the extracted graph documents.

    Args:
        graph_documents (list): A list of GraphDocument objects with nodes and relationships.

    Returns:
        pyvis.network.Network: The visualized network graph object.
    """
    # Create network
    net = Network(height="1200px", width="100%", directed=True,
                      notebook=False, bgcolor="#222222", font_color="white", filter_menu=True, cdn_resources='remote') 

    nodes = graph_documents[0].nodes
    relationships = graph_documents[0].relationships

    # Build lookup for valid nodes
    node_dict = {node.id: node for node in nodes}
    
    # Filter out invalid edges and collect valid node IDs
    valid_edges = []
    valid_node_ids = set()
    for rel in relationships:
        if rel.source.id in node_dict and rel.target.id in node_dict:
            valid_edges.append(rel)
            valid_node_ids.update([rel.source.id, rel.target.id])

    # Track which nodes are part of any relationship
    connected_node_ids = set()
    for rel in relationships:
        connected_node_ids.add(rel.source.id)
        connected_node_ids.add(rel.target.id)

    # Add valid nodes to the graph
    for node_id in valid_node_ids:
        node = node_dict[node_id]
        try:
            net.add_node(node.id, label=node.id, title=node.type, group=node.type)
        except:
            continue  # Skip node if error occurs

    # Add valid edges to the graph
    for rel in valid_edges:
        try:
            net.add_edge(rel.source.id, rel.target.id, label=rel.type.lower())
        except:
            continue  # Skip edge if error occurs

    # Configure graph layout and physics
    net.set_options("""
        {
            "physics": {
                "forceAtlas2Based": {
                    "gravitationalConstant": -100,
                    "centralGravity": 0.01,
                    "springLength": 200,
                    "springConstant": 0.08
                },
                "minVelocity": 0.75,
                "solver": "forceAtlas2Based"
            }
        }
    """)

    output_file = "knowledge_graph.html"
    try:
        net.save_graph(output_file)
        print(f"Graph saved to {os.path.abspath(output_file)}")
        return net
    except Exception as e:
        print(f"Error saving graph: {e}")
        return None


def generate_knowledge_graph(text):
    """
    Generates and visualizes a knowledge graph from input text.

    This function runs the graph extraction asynchronously and then visualizes
    the resulting graph using PyVis.

    Args:
        text (str): Input text to convert into a knowledge graph.

    Returns:
        pyvis.network.Network: The visualized network graph object.
    """
    try:
        graph_documents = asyncio.run(extract_graph_data(text))
        net = visualize_graph(graph_documents)
        return net
    except Exception as e:
        if "insufficient_quota" in str(e) or "rate_limit" in str(e).lower():
            raise Exception("API quota exceeded. Please check your API account billing and usage limits.")
        elif "model" in str(e).lower() and "load" in str(e).lower():
            raise Exception("Error loading the Hugging Face model. Please check your internet connection or try a different model.")
        else:
            raise Exception(f"Error generating knowledge graph: {str(e)}")