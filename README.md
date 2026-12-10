# BrowseInfo Odoo Module Semantic Search & Recommender

A powerful hybrid semantic search and recommendation platform for Odoo modules. This project crawls BrowseInfo modules from the Odoo App Store, encodes their metadata (titles, descriptions, summaries, categories, and features) using state-of-the-art sentence embeddings, and builds a fast similarity search index using FAISS. The search system employs a custom hybrid scoring system combining semantic vector similarity with keyword-level boosting.

---

## 🚀 Key Features

* **Semantic Search Engine**: Uses `sentence-transformers` (`all-MiniLM-L6-v2`) to understand the user's natural language requirements and query intent.
* **Fast Vector Similarity Index**: Implemented using `FAISS` (Facebook AI Similarity Search) for high-performance retrieval.
* **Hybrid Scoring & Boosting**: Leverages a custom heuristic search algorithm that boosts similarity scores based on exact matching of keywords in Titles, Categories, and Summaries.
* **Interactive Web App**: A Flask-based user interface to interactively search modules, view features, and get recommendations.
* **Automated Reporting Tool**: Standalone script to perform queries and generate formatted `.xlsx` (Excel) and `.docx` (Word) reports.
* **Data Scraper Pipeline**: High-speed scraper using thread pooling to crawl module details directly from the Odoo App Store.

---

## 📂 Project Structure

* 🖥️ **Web Interface & Search App**
  * [app.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/app.py): The main Flask web server.
  * [recommender.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/recommender.py): Core hybrid recommender engine logic with semantic scoring and keyword boosts.
  * `templates/` & `static/`: HTML templates and styling for the search interface.

* 🧠 **AI & Search Pipelines**
  * [embeddings.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/embeddings.py): Generates vector embeddings from JSON modules using `sentence-transformers`.
  * [faiss_index.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/faiss_index.py): Creates and saves the L2-normalized FAISS Index (`odoo_modules_index.faiss`) for Cosine Similarity.
  * `search/`
    * [search/semantic_search.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/search/semantic_search.py): Standalone script to run queries and generate Word/Excel reports.

* 🕷️ **Scraper**
  * `scrapper/`
    * [scrapper/browseinfo_scraper.py](file:///Users/mowebdevices/Downloads/browseinfo-search-main%202/scrapper/browseinfo_scraper.py): Scrapes apps.odoo.com using multithreading.

* 📦 **Data & Indexes**
  * `merged_modules.json` / `module_metadata.json`: The database of modules.
  * `odoo_module_embeddings.npy`: Pre-computed vector embeddings.
  * `odoo_modules_index.faiss`: Pre-built FAISS index.

---

## 🛠️ Setup & Installation

### 1. Prerequisite: Python Interpreter
This project requires Python 3.9+ and relies on a virtual environment (`.venv`) containing pre-installed libraries like `torch`, `faiss-cpu`, and `sentence-transformers`.

> [!WARNING]
> Do **not** use the default system-level Python interpreter to run these scripts as it will cause `ModuleNotFoundError` for `faiss` or `sentence_transformers`.

### 2. Activate the Virtual Environment
Navigate to the project root and run:
```bash
# On macOS/Linux
source .venv/bin/activate

# On Windows
.venv\Scripts\activate
```

If you need to reinstall or update dependencies:
```bash
pip install -r requirements.txt
```

---

## 💻 How to Run

### Run the Web Interface
Start the Flask development server:
```bash
python app.py
```
Open [http://127.0.0.1:5001](http://127.0.0.1:5001) in your browser to start searching.

### Generate Excel & Word Reports
To perform a custom query and generate search reports (Word and Excel sheets) under the project root:
```bash
python search/semantic_search.py
```

### Crawl / Update Module Data
To scrape new modules from the Odoo App Store:
```bash
python scrapper/browseinfo_scraper.py
```

### Rebuild Embeddings & FAISS Index
If you update `merged_modules.json` and want to refresh the index:
1. Re-encode the modules:
   ```bash
   python embeddings.py
   ```
2. Build the FAISS index:
   ```bash
   python faiss_index.py
   ```
