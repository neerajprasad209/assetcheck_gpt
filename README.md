# AssetCheck-GPT

A Python-based system for automated product information extraction using web search and Google's Gemini AI model. The system specializes in identifying and classifying asset information from model numbers and asset classifications.

## Overview

AssetCheck-GPT is designed to automate the process of extracting detailed product information by combining web search capabilities with AI-powered analysis. It's particularly useful for organizations needing to maintain accurate asset databases with minimal manual intervention.

## System Architecture

### High-Level Components

```mermaid
graph TD
    A[Main Application] --> B[Inference Agent]
    B --> C[Web Search]
    B --> D[Gemini AI Handler]
    E[Configuration] --> A
    F[Logger] --> A
```

The system consists of the following key components:

1. **Inference Agent**
   - Core component responsible for orchestrating the information extraction process
   - Manages retry logic and fallback mechanisms
   - Coordinates between web search and AI analysis

2. **Web Search Module**
   - Handles external web queries
   - Processes and filters search results
   - Provides relevant context for AI analysis

3. **Gemini AI Handler**
   - Manages communication with Google's Gemini AI model
   - Processes natural language responses
   - Extracts structured information from AI outputs

4. **Configuration System**
   - Centralizes application settings
   - Manages environment variables
   - Handles path configurations

5. **Logging System**
   - Provides comprehensive logging capabilities
   - Maintains daily log files
   - Supports debugging and monitoring

## Input Payload

The system accepts input in JSON format with the following structure:

```json
{
  "asset_classification_guid2": "",
  "asset_classification_name": "Generator (Diesel)",
  "manufacturer": "Cummins",
  "model_number": "450"
}
```

### Field Descriptions

- **asset_classification_guid2**: Optional identifier for asset classification
- **asset_classification_name**: Required field specifying the type of asset
- **manufacturer**: Optional field for the asset manufacturer
- **model_number**: Required field containing the asset model number

### Input Processing

1. **Validation**
   - Checks for required fields (model_number and asset_classification_name)
   - Validates field content is non-empty
   - Strips whitespace from input values

2. **Error Handling**
   - Raises custom exceptions for missing required fields
   - Provides detailed error messages for invalid input
   - Implements retry logic for processing failures

3. **Fallback Mechanism**
   - Default values provided for non-critical fields
   - Fallback output structure maintained for error cases
   - Preserves original model number in fallback responses

### Data Flow

1. Input Processing
   - Accepts model number and asset classification
   - Validates input parameters
   - Prepares search queries

2. Information Extraction
   - Performs web searches
   - Analyzes search results
   - Generates AI prompts
   - Processes AI responses

3. Output Generation
   - Validates extracted information
   - Applies fallback mechanisms if needed
   - Returns structured product data

## Project Structure

```
.
├── config/
│   ├── config.py          # Application configuration
│   └── path_config.py     # Path management
├── src/
│   ├── custom_exception.py # Custom error handling
│   ├── gemini_handler.py   # Gemini AI integration
│   ├── inference_agent.py  # Core logic
│   ├── logger.py          # Logging system
│   ├── web_search.py      # Web search functionality
│   └── prompts/           # AI prompt templates
├── main.py                # Application entry point
├── requirements.txt       # Dependencies
└── pyproject.toml        # Project metadata
```

## Development Lifecycle

### 1. Setup and Installation

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows
.venv\Scripts\activate
# On Unix or MacOS
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

1. Create a `.env` file with required API keys:
```env
GEMINI_API_KEY=your_api_key_here
TAVILY_API_KEY=your_api_key_here
```

2. Verify configuration settings in `config/config.py`

### 3. Development Workflow

1. **Code Development**
   - Follow modular architecture
   - Implement error handling
   - Add logging statements

2. **Testing**
   - Unit tests for components
   - Integration tests for workflows
   - Error case validation

3. **Deployment**
   - Environment validation
   - Configuration verification
   - Logging setup

### 4. Maintenance

- Monitor log files in `/logs` directory
- Review and update API keys as needed
- Maintain dependency versions

## Prerequisites

- Python 3.12 or higher
- Access to Gemini AI API
- Access to Tavily Search API
- Internet connectivity for web searches

## Technical Requirements

- **Operating System**: Cross-platform (Windows, macOS, Linux)
- **Memory**: Minimum 4GB RAM recommended
- **Storage**: 1GB free space for application and logs
- **Network**: Stable internet connection required

## Design Assumptions

1. **Input Processing**
   - Model numbers are unique identifiers for assets
   - Asset classifications are standardized across the system
   - Input data is provided in UTF-8 encoded JSON format

2. **Search Functionality**
   - Web search results contain relevant product information
   - Search queries combine model number and asset classification
   - Maximum of 5 search results are sufficient for analysis

3. **AI Processing**
   - Gemini AI can extract structured data from unstructured text
   - AI responses follow a consistent JSON format
   - Processing retries can overcome temporary AI service issues

4. **System Operation**
   - System operates in an environment with stable internet connectivity
   - API keys are properly configured and valid
   - Sufficient disk space is available for logging
   - Single-threaded processing is adequate for the workload

5. **Data Quality**
   - Manufacturer names are standardized
   - Model numbers follow consistent patterns
   - Asset classifications are predefined and valid

## Error Handling

The system implements comprehensive error handling:
- Custom exceptions for specific error cases
- Retry mechanisms for transient failures
- Fallback outputs for unresolvable cases
- Detailed logging for troubleshooting

## Security Considerations

- API keys stored in environment variables
- No sensitive data logged
- Input validation to prevent injection
- Rate limiting for API calls

## Performance Considerations

- Configurable retry attempts
- Caching of frequent searches
- Optimized API usage
- Efficient logging implementation

## Future Enhancements

1. Additional AI model support
2. Enhanced caching mechanisms
3. Advanced error recovery
4. Extended asset classification
5. API endpoint implementation

## License

This project is proprietary and confidential. All rights reserved.