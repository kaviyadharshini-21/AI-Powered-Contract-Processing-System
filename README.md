# Contract Analysis Pipeline

A comprehensive Python application that loads PDF contracts and performs complete analysis including entity extraction, clause analysis, risk assessment, and summarization using Large Language Models (LLM).

## Features

- **PDF Loading**: Loads PDF documents and splits them into manageable chunks
- **Entity Extraction**: Extracts parties, dates, financial details, and obligations from contracts
- **Clause Analysis**: Analyzes and classifies contract clauses (Standard, Non-standard, Risky)
- **Risk Assessment**: Assigns risk scores to individual clauses and overall contract
- **Contract Summarization**: Generates comprehensive 5-point contract summaries
- **Clean Output**: Provides organized, deduplicated results with detailed explanations
- **Error Handling**: Robust error handling for file operations and API calls
- **Results Export**: Saves complete analysis results to JSON file

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Complete Analysis Pipeline
```bash
python main.py
```

This will run the complete analysis pipeline:
1. Load and process the PDF contract
2. Extract key entities (parties, dates, financial details, obligations)
3. Analyze and classify contract clauses
4. Assign risk scores to clauses and overall contract
5. Generate comprehensive contract summary
6. Save results to JSON file

### Individual Module Testing
```bash
python test_comprehensive.py
```

This will test each module individually and then run the integrated pipeline.

### Programmatic Usage
```python
from modules.load import load_and_process_pdf
from modules.extraction import extract_entities, print_extracted_entities
from modules.Clauseanalysis import analyze_and_classify_clauses
from modules.riskscore import assign_risk_scores_to_contract
from modules.summarization import generate_contract_summary

# Load PDF
chunks = load_and_process_pdf("path/to/contract.pdf")

# Extract entities
entities = extract_entities(chunks)

# Analyze clauses
clause_analysis = analyze_and_classify_clauses(chunks)

# Assess risks
risk_assessment = assign_risk_scores_to_contract(chunks)

# Generate summary
full_text = "\n".join(chunks)
summary = generate_contract_summary(full_text)
```

## Configuration

The system uses Groq's LLM API. Make sure your API key is properly set in all modules:

```python
GROQ_API_KEY = "your_api_key_here"
```

## Project Structure

```
├── main.py                    # Main entry point with complete pipeline
├── test_comprehensive.py      # Comprehensive test suite
├── modules/
│   ├── load.py               # PDF loading and processing
│   ├── extraction.py         # Entity extraction using LLM
│   ├── Clauseanalysis.py     # Clause analysis and classification
│   ├── riskscore.py         # Risk assessment and scoring
│   ├── summarization.py     # Contract summarization
│   ├── analysis.py          # Analysis module (placeholder)
│   └── riskscore.py         # Risk scoring module
├── data/
│   └── SampleContract.pdf   # Sample contract file
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Analysis Components

### 1. Entity Extraction
Extracts structured information from contracts:
- **Parties**: Contract participants (companies, individuals)
- **Dates**: Important dates (effective dates, expiry dates, etc.)
- **Financial Details**: Amounts, currencies, payment terms
- **Obligations**: Deliverables and responsibilities

### 2. Clause Analysis
Classifies contract clauses into categories:
- **Standard**: Common, low-risk clauses
- **Non-standard**: Unusual but acceptable clauses
- **Risky**: Potentially problematic clauses

### 3. Risk Assessment
Assigns risk scores (0-10) based on:
- Non-compete clauses (Score: 6)
- Confidentiality clauses (Score: 3)
- Force majeure clauses (Score: 2)
- Indemnification clauses (Score: 8)
- Termination without cause (Score: 7)
- Limitation of liability (Score: 5)
- Payment terms delay (Score: 5)
- Governing law unfavorable (Score: 9)
- Ambiguous language (Score: 6-8)

### 4. Contract Summarization
Generates 5-point summaries covering:
1. Parties involved
2. Duration and dates
3. Financial terms
4. Primary obligations
5. Termination clauses

## Output Files

The system generates:
- **Console Output**: Detailed analysis results with progress indicators
- **JSON Export**: Complete results saved to `contract_analysis_results.json`
- **Error Logging**: Comprehensive error handling and reporting

## Error Handling

The system includes comprehensive error handling for:
- Missing or invalid PDF files
- API connection issues
- Individual chunk processing failures
- Invalid file paths
- Module-specific errors

## Dependencies

- `langchain`: Framework for LLM applications
- `langchain-community`: Community integrations
- `langchain-core`: Core LangChain functionality
- `langchain-groq`: Groq LLM integration
- `pydantic`: Data validation and modeling
- `pypdf`: PDF processing
- `python-dotenv`: Environment variable management
- `typing-extensions`: Enhanced type hints

## API Models Used

- **Entity Extraction**: `deepseek-r1-distill-llama-70b`
- **Clause Analysis**: `llama-3.3-70b-versatile`
- **Risk Assessment**: `llama-3.3-70b-versatile`
- **Summarization**: `llama-3.3-70b-versatile`

## Performance Notes

- Chunk size: 5000 characters (configurable in `load.py`)
- Chunk overlap: 100 characters
- Progress indicators for long-running operations
- Deduplication of extracted entities
- Error recovery for individual chunk failures
