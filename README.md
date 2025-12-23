# Knowledge Graph Generator from Kaggle Datasets

🧠 **AI-Powered Knowledge Graph Generator** that transforms any Kaggle dataset into interactive knowledge graphs using free, open-source AI models!

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-v1.32+-red.svg)
![SpaCy](https://img.shields.io/badge/spacy-v3.7+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🚀 Features

- **🔄 Kaggle Dataset Integration**: Automatically downloads and processes any Kaggle dataset
- **🧠 AI-Powered Entity Extraction**: Uses SpaCy NLP for intelligent entity and relationship detection
- **📊 Interactive Visualizations**: Creates beautiful, interactive knowledge graphs with PyVis
- **📁 Multi-Format Support**: Handles CSV, TXT, and JSON files seamlessly
- **💰 100% Free**: No API keys required - runs entirely on open-source models
- **🖥️ Local Processing**: Everything runs on your machine for privacy and speed

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **NLP**: SpaCy with en_core_web_sm model
- **Visualization**: PyVis (vis.js wrapper)
- **Data Processing**: Pandas
- **Dataset Integration**: KaggleHub
- **Graph Generation**: NetworkX

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/Mummadi-shiva-ganesh/research-paper-into-knowledge-grpah.git
cd research-paper-into-knowledge-grpah
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download SpaCy English model**
```bash
python -m spacy download en_core_web_sm
```

## 🚀 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Using Different Data Sources

#### 1. Kaggle Dataset (Recommended)
- Select "Kaggle Dataset" in the sidebar
- Enter any Kaggle dataset identifier (e.g., `cdeotte/brain-eeg-spectrograms`)
- Click "Download & Analyze Dataset"
- Select a file from the dataset to analyze
- Generate your knowledge graph!

#### 2. Upload Text File
- Select "Upload txt" in the sidebar
- Upload any .txt file
- Click "Generate Knowledge Graph"

#### 3. Direct Text Input
- Select "Input text" in the sidebar
- Type or paste your text
- Click "Generate Knowledge Graph"

## 📊 Example Datasets

The application works great with these types of datasets:
- Research papers and academic texts
- News articles and reports
- Product descriptions and reviews
- Medical case studies
- Legal documents
- Social media data

**Pre-configured example**: `cdeotte/brain-eeg-spectrograms`

## 🎯 How It Works

1. **Data Ingestion**: Downloads and reads dataset files
2. **Text Processing**: Extracts meaningful text from various file formats
3. **Entity Recognition**: Uses SpaCy to identify people, organizations, locations, etc.
4. **Relationship Extraction**: Finds connections between entities using dependency parsing
5. **Graph Generation**: Creates an interactive network visualization
6. **Interactive Display**: Renders the graph with filtering and exploration capabilities

## 🔧 Configuration

### Supported Entity Types
- PERSON: People and characters
- ORG: Organizations and companies
- GPE: Geopolitical entities (countries, cities)
- PRODUCT: Products and services
- EVENT: Events and occurrences
- WORK_OF_ART: Creative works
- LAW: Legal documents and laws
- LANGUAGE: Languages

### Graph Customization
The knowledge graphs feature:
- Color-coded nodes by entity type
- Interactive drag-and-drop interface
- Zoom and pan capabilities
- Relationship labels on edges
- Filtering options
- Physics-based layout

## 📁 Project Structure

```
├── app.py                           # Main Streamlit application
├── generate_knowledge_graph_simple.py  # SpaCy-based knowledge graph generator
├── dataset_handler.py               # Kaggle dataset integration
├── requirements.txt                 # Python dependencies
├── README.md                       # Project documentation
├── .gitignore                      # Git ignore rules
└── .env                           # Environment variables (optional)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [SpaCy](https://spacy.io/) for excellent NLP capabilities
- [Streamlit](https://streamlit.io/) for the amazing web framework
- [PyVis](https://pyvis.readthedocs.io/) for beautiful graph visualizations
- [Kaggle](https://www.kaggle.com/) for providing amazing datasets

## 📞 Contact

**Mummadi Shiva Ganesh**
- GitHub: [@Mummadi-shiva-ganesh](https://github.com/Mummadi-shiva-ganesh)
- LinkedIn: [Connect with me](https://linkedin.com/in/your-profile)

## 🔮 Future Enhancements

- [ ] Support for more file formats (PDF, DOCX, etc.)
- [ ] Advanced graph analytics and metrics
- [ ] Export capabilities (PNG, SVG, GraphML)
- [ ] Batch processing for multiple datasets
- [ ] Custom entity type definitions
- [ ] Graph comparison tools
- [ ] API endpoint for programmatic access

---

⭐ **Star this repository if you found it helpful!**