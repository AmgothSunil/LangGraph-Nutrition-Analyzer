# 🥗 AI-Powered Nutrition Analyzer

> An intelligent nutrition assistant that analyzes food images using AI to detect food items, calculate calories & protein content, and answer nutrition-related questions through conversational AI.

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.116+-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.49+-red.svg)](https://streamlit.io/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.6+-orange.svg)](https://langchain-ai.github.io/langgraph/)

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Development](#-development)
- [Deployment](#-deployment)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- **🔍 Food Recognition** – Upload an image and let Gemini AI identify all visible food items with quantities and sizes
- **📊 Calorie & Protein Calculation** – Automatic nutrition facts retrieval using Nutritionix API for accurate calorie and protein content
- **💬 Interactive Q&A** – Ask follow-up questions about your meal analysis (e.g., "How much protein is in the rice?")
- **📚 Wikipedia Integration** – Get additional nutrition information and health benefits from Wikipedia
- **🧠 Conversation Memory** – Context-aware conversations that remember your analysis using LangGraph's MemorySaver
- **🎨 Modern UI** – Clean, user-friendly Streamlit interface for seamless interaction
- **🔄 MCP Server Architecture** – Model Context Protocol (MCP) server for modular tool serving

---

## 🛠 Tech Stack

### Core Frameworks
- **[LangGraph](https://langchain-ai.github.io/langgraph/)** – Workflow orchestration, state management, and conversation memory
- **[Streamlit](https://streamlit.io/)** – Frontend web application interface
- **[FastAPI](https://fastapi.tiangolo.com/)** – High-performance backend API server
- **[FastMCP](https://github.com/modelcontextprotocol/python-sdk)** – Model Context Protocol implementation for tool serving

### AI & ML Services
- **[Google Gemini 2.5 Flash](https://ai.google.dev/)** – Vision model for food recognition and LLM for reasoning
- **[LangChain](https://www.langchain.com/)** – LLM application framework and integrations
- **[LangChain MCP Adapters](https://python.langchain.com/)** – MCP client adapters for LangChain

### APIs & Services
- **[Nutritionix API](https://www.nutritionix.com/)** – Nutrition facts database (calories, protein, macros)
- **[Wikipedia API](https://www.mediawiki.org/wiki/API)** – Additional nutrition and health information

### Development Tools
- **Python 3.13+** – Programming language
- **Uvicorn** – ASGI server for FastAPI
- **Pillow** – Image processing
- **Python-dotenv** – Environment variable management

---

## 🏗 Architecture

```
┌─────────────────┐
│  Streamlit UI   │
│    (app.py)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LangGraph      │
│  (client.py)    │
│                 │
│  ┌───────────┐  │
│  │ Identify  │  │
│  │  Foods    │  │
│  └─────┬─────┘  │
│        │        │
│  ┌─────▼─────┐  │
│  │  Fetch    │──┼──┐
│  │ Calories  │  │  │
│  └───────────┘  │  │
│                 │  │
│  ┌───────────┐  │  │
│  │   User    │  │  │
│  │   Query   │──┼──┘
│  └───────────┘  │
└────────┬────────┘
         │
         │ HTTP/MCP
         ▼
┌─────────────────┐
│   FastAPI MCP   │
│  (server.py)    │
│                 │
│  ┌───────────┐  │
│  │ Nutrition │  │
│  │   Fetch   │  │
│  └───────────┘  │
│                 │
│  ┌───────────┐  │
│  │   Wiki    │  │
│  │  Search   │  │
│  └───────────┘  │
└─────────────────┘
```

### Workflow

1. **Image Upload** → User uploads a food image through Streamlit UI
2. **Food Identification** → Gemini Vision API identifies food items with quantities
3. **Nutrition Lookup** → LangGraph agent uses MCP tools to fetch nutrition data from Nutritionix
4. **Results Display** → Nutrition facts are displayed to the user
5. **Interactive Q&A** → User can ask follow-up questions using the conversational agent
6. **Context Retention** → LangGraph memory maintains conversation context

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.13 or higher** – [Download Python](https://www.python.org/downloads/)
- **pip** – Python package installer (usually comes with Python)
- **API Keys**:
  - Google Gemini API Key – [Get from Google AI Studio](https://aistudio.google.com/app/apikey)
  - Nutritionix API Credentials – [Sign up at Nutritionix](https://www.nutritionix.com/business/api)
  - LangChain API Key (optional) – [Get from LangSmith](https://smith.langchain.com/)

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sunilpowar5/LangGraph-MCP-Nutrition-Analyzer.git
cd LangGraph-MCP-Nutrition-Analyzer
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or using `uv` (recommended for faster installation):

```bash
uv pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env  # If .env.example exists
```

Add your API keys to `.env`:

```env
# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key_here

# Nutritionix API
NUTRITIONIX_APP_ID=your_nutritionix_app_id
NUTRITIONIX_API_KEY=your_nutritionix_api_key

# LangChain (optional, for tracing)
LANGCHAIN_API_KEY=your_langchain_api_key
LANGCHAIN_PROJECT=AI Nutrition Analysis
LANGCHAIN_TRACING_V2=true
```

> **Note:** Never commit your `.env` file to version control. It's already included in `.gitignore`.

---

## 🎯 Usage

### Starting the Backend Server (MCP Server)

In a terminal, start the FastAPI server:

```bash
# Option 1: Using Python
python server.py

# Option 2: Using Uvicorn directly
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```

The server will start at `http://localhost:8000`

**Health Check:**
```bash
curl http://localhost:8000/health
```

### Starting the Frontend (Streamlit)

In a separate terminal, start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Using the Application

1. **Upload Image** – Click "Upload a food image" and select a JPG/PNG image
2. **View Analysis** – Wait for the AI to identify foods and calculate nutrition facts
3. **Ask Questions** – Use the chat interface to ask follow-up questions:
   - "Is this meal healthy?"
   - "What are the benefits of [food item]?"
   - "How much protein is in this meal?"
4. **New Session** – Click "Start New Session" to reset and analyze a new image

### Example Workflow

```
Upload: 🍌 + 🥛 image
         ↓
Analysis: 
• Banana (1 medium): 105 calories, 1.3g protein
• Milk (1 cup): 103 calories, 8g protein
• Total: 208 calories, 9.3g protein
         ↓
Question: "What are the benefits of milk?"
         ↓
Response: [Wikipedia information about milk benefits]
```

---

## 📂 Project Structure

```
LangGraph-MCP-Nutrition-Analyzer/
│
├── app.py                 # Streamlit frontend application
├── client.py              # LangGraph workflow and graph definition
├── server.py              # FastAPI MCP server with nutrition tools
│
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Project metadata and dependencies
├── uv.lock                # Dependency lock file (for uv)
│
├── .env                   # Environment variables (not in git)
├── .env.example           # Example environment file
├── .gitignore             # Git ignore rules
│
└── README.md              # This file
```

### Key Files Explained

- **`app.py`** – Streamlit UI with image upload, chat interface, and session management
- **`client.py`** – LangGraph state graph with nodes for food identification, calorie fetching, and Q&A
- **`server.py`** – FastAPI server exposing MCP tools (nutrition_fetch, wiki_search) via Model Context Protocol

---

## 📚 API Documentation

### MCP Server Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "Nutrition Tool Server is running"
}
```

#### MCP Tools

The server exposes the following tools via MCP:

##### `nutrition_fetch`
Fetches nutrition information from Nutritionix API.

**Parameters:**
- `query` (string): Natural language food description (e.g., "2 bananas", "1 cup of milk")

**Returns:**
```json
{
  "foods": [
    {
      "food_name": "banana",
      "nf_calories": 105,
      "nf_protein": 1.3,
      ...
    }
  ]
}
```

##### `wiki_search`
Searches Wikipedia for information.

**Parameters:**
- `query` (string): Search query

**Returns:**
- String: Wikipedia article summary

---

## 🔧 Development

### Running in Development Mode

**Backend (with auto-reload):**
```bash
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend (with auto-reload):**
```bash
streamlit run app.py --server.runOnSave true
```

### Code Structure

#### LangGraph State
```python
class CalorieState(TypedDict):
    image_bytes: Optional[bytes]
    mime: Optional[str]
    food_items: Optional[str]
    result: Optional[str]
    user_query: Optional[str]
    user_result: Optional[str]
```

#### Graph Nodes
1. **`identify_foods`** – Uses Gemini Vision to detect food items
2. **`fetch_calories`** – Uses ReAct agent with MCP tools to get nutrition data
3. **`user_query`** – Handles conversational Q&A with context

### Adding New Tools

To add a new MCP tool:

1. Edit `server.py` and add a new tool function:
```python
@mcp.tool()
def your_new_tool(param: str) -> dict:
    """Tool description"""
    # Implementation
    return result
```

2. The tool will automatically be available to LangGraph agents via MCP.

---

## 🚢 Deployment

### Deploying Backend Server

#### Option 1: Render

1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn server:app --host 0.0.0.0 --port $PORT`
5. Add environment variables in Render dashboard

#### Option 2: Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.13-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t nutrition-analyzer .
docker run -p 8000:8000 --env-file .env nutrition-analyzer
```

### Deploying Frontend

#### Streamlit Cloud

1. Push code to GitHub
2. Connect repository to [Streamlit Cloud](https://streamlit.io/cloud)
3. Set main file path: `app.py`
4. Add secrets for environment variables
5. Deploy!

### Environment Variables for Production

Ensure all API keys are set in your deployment platform's environment variables section.

---

## 🐛 Troubleshooting

### Common Issues

#### 1. "Error fetching tools: unhandled errors in a TaskGroup"

**Cause:** Backend MCP server is not running or not accessible.

**Solution:**
- Ensure `server.py` is running on port 8000
- Check if `http://localhost:8000/health` returns a response
- Verify the MCP endpoint is correct in `client.py` (line 40)

#### 2. "ModuleNotFoundError: No module named 'fastmcp'"

**Cause:** Dependencies not installed.

**Solution:**
```bash
pip install -r requirements.txt
```

#### 3. "API Key Error" or "401 Unauthorized"

**Cause:** Missing or invalid API keys.

**Solution:**
- Verify `.env` file exists and contains valid keys
- Check that environment variables are loaded correctly
- Ensure API keys have proper permissions

#### 4. "Image analysis failed"

**Cause:** Invalid image format or Gemini API issue.

**Solution:**
- Ensure image is JPG, JPEG, or PNG format
- Check image file size (should be reasonable)
- Verify Gemini API key is valid and has quota remaining

#### 5. Backend returns 500 Internal Server Error

**Cause:** FastMCP mounting issue or missing dependencies.

**Solution:**
- Ensure FastMCP tools are registered before mounting (check `server.py`)
- Verify all server dependencies are installed
- Check server logs for detailed error messages

### Getting Help

- **Open an Issue** – [GitHub Issues](https://github.com/sunilpowar5/LangGraph-MCP-Nutrition-Analyzer/issues)
- **Check Logs** – Review terminal output for detailed error messages
- **Verify Setup** – Ensure all prerequisites are met

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to new functions
- Update README.md if adding new features
- Write clear commit messages
- Test your changes before submitting

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details (if applicable).

---

## 🙏 Acknowledgments

- [LangChain](https://www.langchain.com/) for the amazing LLM framework
- [Google Gemini](https://ai.google.dev/) for vision and language models
- [Nutritionix](https://www.nutritionix.com/) for nutrition data API
- [Streamlit](https://streamlit.io/) for the excellent UI framework
- [FastAPI](https://fastapi.tiangolo.com/) for the high-performance API framework
- [Model Context Protocol](https://modelcontextprotocol.io/) for the tool serving architecture

---

## 📧 Contact & Support

- **Author:** [Sunil Powar](https://github.com/sunilpowar5)
- **Repository:** [LangGraph-MCP-Nutrition-Analyzer](https://github.com/sunilpowar5/LangGraph-MCP-Nutrition-Analyzer)
- **Issues:** [GitHub Issues](https://github.com/sunilpowar5/LangGraph-MCP-Nutrition-Analyzer/issues)

---

## 🗺 Roadmap

- [ ] Multi-food image segmentation with bounding boxes
- [ ] Support for additional nutrition APIs
- [ ] User history and persistent storage
- [ ] Mobile-responsive UI improvements
- [ ] Batch image processing
- [ ] Export analysis reports (PDF/CSV)
- [ ] Integration with fitness tracking apps
- [ ] Multi-language support
- [ ] Advanced meal planning features

---

**Made with ❤️ using LangGraph, Gemini, and Streamlit**
