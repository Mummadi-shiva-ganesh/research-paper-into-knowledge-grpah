import kagglehub
import pandas as pd
import os
import streamlit as st
from pathlib import Path

def download_kaggle_dataset(dataset_name="cdeotte/brain-eeg-spectrograms"):
    """
    Download Kaggle dataset and return the path.
    
    Args:
        dataset_name (str): Kaggle dataset identifier
        
    Returns:
        str: Path to downloaded dataset
    """
    try:
        with st.spinner(f"Downloading dataset: {dataset_name}..."):
            path = kagglehub.dataset_download(dataset_name)
            st.success(f"Dataset downloaded successfully!")
            return path
    except Exception as e:
        st.error(f"Error downloading dataset: {str(e)}")
        return None

def explore_dataset_files(dataset_path):
    """
    Explore and list files in the dataset directory.
    
    Args:
        dataset_path (str): Path to dataset directory
        
    Returns:
        list: List of file paths
    """
    if not dataset_path or not os.path.exists(dataset_path):
        return []
    
    files = []
    for root, dirs, filenames in os.walk(dataset_path):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            files.append(file_path)
    
    return files

def read_dataset_files(dataset_path, file_extensions=['.csv', '.txt', '.json']):
    """
    Read text-based files from the dataset.
    
    Args:
        dataset_path (str): Path to dataset directory
        file_extensions (list): List of file extensions to read
        
    Returns:
        dict: Dictionary with filename as key and content as value
    """
    files_content = {}
    
    if not dataset_path or not os.path.exists(dataset_path):
        return files_content
    
    for root, dirs, filenames in os.walk(dataset_path):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            file_ext = Path(filename).suffix.lower()
            
            if file_ext in file_extensions:
                try:
                    if file_ext == '.csv':
                        # Read CSV and convert to text description
                        df = pd.read_csv(file_path)
                        # Create a text description of the dataset
                        text_content = f"Dataset: {filename}\n"
                        text_content += f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n"
                        text_content += f"Columns: {', '.join(df.columns.tolist())}\n\n"
                        
                        # Add sample data description
                        text_content += "Sample data description:\n"
                        for col in df.columns[:10]:  # Limit to first 10 columns
                            if df[col].dtype == 'object':
                                unique_vals = df[col].unique()[:5]  # First 5 unique values
                                text_content += f"- {col}: Contains values like {', '.join(map(str, unique_vals))}\n"
                            else:
                                text_content += f"- {col}: Numeric data, range {df[col].min()} to {df[col].max()}\n"
                        
                        files_content[filename] = text_content
                        
                    elif file_ext == '.txt':
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            files_content[filename] = f.read()
                            
                    elif file_ext == '.json':
                        import json
                        with open(file_path, 'r', encoding='utf-8') as f:
                            json_data = json.load(f)
                            # Convert JSON to readable text
                            files_content[filename] = json.dumps(json_data, indent=2)
                            
                except Exception as e:
                    st.warning(f"Could not read file {filename}: {str(e)}")
                    continue
    
    return files_content

def get_dataset_metadata(dataset_path):
    """
    Get metadata about the dataset.
    
    Args:
        dataset_path (str): Path to dataset directory
        
    Returns:
        dict: Dataset metadata
    """
    if not dataset_path or not os.path.exists(dataset_path):
        return {}
    
    metadata = {
        'total_files': 0,
        'file_types': {},
        'total_size': 0,
        'readable_files': []
    }
    
    for root, dirs, filenames in os.walk(dataset_path):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            file_ext = Path(filename).suffix.lower()
            
            metadata['total_files'] += 1
            
            if file_ext in metadata['file_types']:
                metadata['file_types'][file_ext] += 1
            else:
                metadata['file_types'][file_ext] = 1
            
            try:
                file_size = os.path.getsize(file_path)
                metadata['total_size'] += file_size
            except:
                pass
            
            if file_ext in ['.csv', '.txt', '.json']:
                metadata['readable_files'].append(filename)
    
    return metadata