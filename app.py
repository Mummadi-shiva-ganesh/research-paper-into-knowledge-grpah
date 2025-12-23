# Import necessary modules
import streamlit as st
import streamlit.components.v1 as components  # For embedding custom HTML
from generate_knowledge_graph_simple import generate_knowledge_graph
from dataset_handler import download_kaggle_dataset, explore_dataset_files, read_dataset_files, get_dataset_metadata
import os

# Set up Streamlit page configuration
st.set_page_config(
    page_icon=None, 
    layout="wide",  # Use wide layout for better graph display
    initial_sidebar_state="auto", 
    menu_items=None
)

# Set the title of the app
st.title("Knowledge Graph From Dataset")
st.markdown("*Powered by SpaCy NLP - No API key required!*")

# Add some information about the app
st.markdown("""
This application generates interactive knowledge graphs from Kaggle datasets using free SpaCy NLP models.
The app will download the specified dataset, analyze its content, and create a visual knowledge graph.
""")

# Sidebar section for dataset input
st.sidebar.title("Dataset Configuration")
input_method = st.sidebar.radio(
    "Choose data source:",
    ["Kaggle Dataset", "Upload txt", "Input text"],  # Options for dataset, file upload, or manual input
)

# Case 1: User chooses to use Kaggle dataset
if input_method == "Kaggle Dataset":
    # Dataset name input
    dataset_name = st.sidebar.text_input(
        "Kaggle Dataset Name:", 
        value="cdeotte/brain-eeg-spectrograms",
        help="Enter the Kaggle dataset identifier (e.g., 'username/dataset-name')"
    )
    
    if st.sidebar.button("Download & Analyze Dataset"):
        if dataset_name:
            # Download the dataset
            dataset_path = download_kaggle_dataset(dataset_name)
            
            if dataset_path:
                # Store dataset path in session state
                st.session_state['dataset_path'] = dataset_path
                st.session_state['dataset_name'] = dataset_name
                
                # Get dataset metadata
                metadata = get_dataset_metadata(dataset_path)
                
                # Display dataset information
                st.subheader("Dataset Information")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Files", metadata['total_files'])
                
                with col2:
                    st.metric("Readable Files", len(metadata['readable_files']))
                
                with col3:
                    size_mb = metadata['total_size'] / (1024 * 1024)
                    st.metric("Total Size", f"{size_mb:.1f} MB")
                
                # Show file types
                if metadata['file_types']:
                    st.subheader("File Types")
                    for ext, count in metadata['file_types'].items():
                        st.write(f"- {ext}: {count} files")
                
                # Read dataset files
                files_content = read_dataset_files(dataset_path)
                
                if files_content:
                    st.subheader("Available Files for Analysis")
                    selected_file = st.selectbox(
                        "Select a file to analyze:",
                        list(files_content.keys())
                    )
                    
                    if selected_file and st.button("Generate Knowledge Graph from Selected File"):
                        with st.spinner("Generating knowledge graph from dataset..."):
                            try:
                                text_content = files_content[selected_file]
                                
                                # Limit text length for processing
                                if len(text_content) > 10000:
                                    text_content = text_content[:10000] + "..."
                                    st.info("Text truncated to 10,000 characters for processing.")
                                
                                # Generate knowledge graph
                                net = generate_knowledge_graph(text_content)
                                st.success("Knowledge graph generated successfully!")
                                
                                # Save and display the graph
                                output_file = "knowledge_graph.html"
                                net.save_graph(output_file)
                                
                                with open(output_file, 'r', encoding='utf-8') as f:
                                    components.html(f.read(), height=1000)
                                    
                                # Show file preview
                                with st.expander("View File Content Preview"):
                                    st.text_area("Content:", text_content[:2000], height=200)
                                    
                            except Exception as e:
                                st.error(f"Error generating knowledge graph: {str(e)}")
                else:
                    st.warning("No readable text files found in the dataset.")
        else:
            st.error("Please enter a dataset name.")

# Case 2: User chooses to upload a .txt file
elif input_method == "Upload txt":
    # File uploader widget in the sidebar
    uploaded_file = st.sidebar.file_uploader(label="Upload file", type=["txt"])
    
    if uploaded_file is not None:
        # Read the uploaded file content and decode it as UTF-8 text
        text = uploaded_file.read().decode("utf-8")
 
        # Button to generate the knowledge graph
        if st.sidebar.button("Generate Knowledge Graph"):
            with st.spinner("Generating knowledge graph..."):
                try:
                    # Call the function to generate the graph from the text
                    net = generate_knowledge_graph(text)
                    st.success("Knowledge graph generated successfully!")
                    
                    # Save the graph to an HTML file
                    output_file = "knowledge_graph.html"
                    net.save_graph(output_file) 

                    # Open the HTML file and display it within the Streamlit app
                    HtmlFile = open(output_file, 'r', encoding='utf-8')
                    components.html(HtmlFile.read(), height=1000)
                except Exception as e:
                    st.error(f"Error generating knowledge graph: {str(e)}")
                    if "quota" in str(e).lower():
                        st.info("💡 **Tip**: This might be due to API limits or model loading issues.")
                        st.info("The app is now using free Hugging Face models, so no API key is needed!")
                    elif "model" in str(e).lower():
                        st.info("💡 **Model Loading Issue**: The Hugging Face model might be downloading for the first time.")
                        st.info("Please wait a moment and try again. The model will be cached for future use.")

# Case 3: User chooses to directly input text
else:
    # Text area for manual input
    text = st.sidebar.text_area("Input text", height=300)

    if text:  # Check if the text area is not empty
        if st.sidebar.button("Generate Knowledge Graph"):
            with st.spinner("Generating knowledge graph..."):
                try:
                    # Call the function to generate the graph from the input text
                    net = generate_knowledge_graph(text)
                    st.success("Knowledge graph generated successfully!")
                    
                    # Save the graph to an HTML file
                    output_file = "knowledge_graph.html"
                    net.save_graph(output_file) 

                    # Open the HTML file and display it within the Streamlit app
                    HtmlFile = open(output_file, 'r', encoding='utf-8')
                    components.html(HtmlFile.read(), height=1000)
                except Exception as e:
                    st.error(f"Error generating knowledge graph: {str(e)}")
                    if "quota" in str(e).lower():
                        st.info("💡 **Tip**: This might be due to API limits or model loading issues.")
                        st.info("The app is now using free Hugging Face models, so no API key is needed!")
                    elif "model" in str(e).lower():
                        st.info("💡 **Model Loading Issue**: The Hugging Face model might be downloading for the first time.")
                        st.info("Please wait a moment and try again. The model will be cached for future use.")