# 🎬 YouTube Intelligence Agent - NeuralHackers Hackathon Submission

## 📋 Project Overview

**Team Name:** NeuralHackers  
**Track:** Best Projects & Best Documentation  
**Members:** Ankit Thepe (Team Leader), Aniket Kag, Vishal  

## 🚀 What Our Agent Does

### Problem Statement
Traditional YouTube analysis tools provide basic transcriptions without context, intelligence, or actionable insights. Content creators, researchers, and teams waste hours manually processing video content, taking notes, and sharing insights across platforms.

### Solution: Context-Aware YouTube Intelligence Agent
Our multi-agent system transforms passive video consumption into active intelligence gathering through:

- **🧠 Intelligent Content Analysis**: Advanced transcription, sentiment analysis, and key insight extraction
- **🔄 Multi-Platform Orchestration**: Seamless integration with Google Docs, Slack, and Google Sheets via Composio
- **🤖 Autonomous Workflow Execution**: Smart tool selection based on content analysis
- **📊 Visual Intelligence Dashboard**: Interactive HTML reports with analytics and visualizations
- **⚡ Real-time Processing**: Efficient pipeline with parallel tool execution

## 🛠 Technical Architecture

### Multi-Agent System Design

```
📁 src/
├── agents/
│   ├── orchestrator.py          # Main workflow coordinator
│   ├── video_processor.py       # YouTube analysis engine  
│   ├── decision_engine.py       # Autonomous tool selection
│   ├── tool_executor.py         # Composio integrations
│   └── visual_demo.py          # Dashboard generator
├── tools/
│   └── custom_tools.py         # Extended functionality
└── utils/
    └── config.py               # Environment management
```

### Core Workflow Implementation

```python
class WorkflowOrchestrator:
    """
    Multi-agent orchestrator using Composio for tool routing
    """
    def execute_complete_workflow(self, youtube_url: str, analysis_data: Dict) -> Dict:
        # Step 1: Autonomous Tool Selection
        selected_tools = self.decision_engine.select_tools_based_on_content(analysis_data)
        
        # Step 2: Generate Workflow Strategy  
        workflow_strategy = self.decision_engine.generate_workflow_strategy(
            analysis_data, selected_tools
        )
        
        # Step 3: Parallel Tool Execution via Composio
        execution_results = {}
        if 'google_docs' in selected_tools:
            execution_results['google_docs'] = self.tool_executor.execute_google_docs(analysis_data)
        if 'slack' in selected_tools:
            execution_results['slack'] = self.tool_executor.execute_slack_notification(analysis_data)
        if 'google_sheets' in selected_tools:
            execution_results['google_sheets'] = self.tool_executor.execute_google_sheets(analysis_data)
```

## 🏃‍♂️ How to Run the Project Locally

### Prerequisites
- Python 3.8+
- Composio Account & API Key
- Groq API Key (for fast transcription)
- Optional: Google Workspace, Slack tokens for integrations

### Quick Start Installation

```bash
# Clone the repository
git clone https://github.com/neuralhackers/youtube-intelligence-agent.git
cd youtube-intelligence-agent

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys (see below)
```

### Environment Variables Setup

Create a `.env` file with the following configuration:

```bash
# Required - Core functionality
COMPOSIO_API_KEY=your_composio_api_key_here
GROQ_API_KEY=your_groq_api_key_here

# Optional - Enhanced integrations (set to true/false)
ENABLE_GOOGLE_DOCS=true
ENABLE_SLACK=true  
ENABLE_GOOGLE_SHEETS=true

# Tool-specific credentials (required if enabled above)
GOOGLE_DOCS_TOKEN=your_google_docs_token
SLACK_BOT_TOKEN=your_slack_bot_token  
SLACK_CHANNEL=#your-channel
GOOGLE_SHEETS_TOKEN=your_sheets_token
```

### Running the Agent

```bash
# Basic usage - analyze any YouTube video
python main.py "https://www.youtube.com/watch?v=your_video_id"

# Example with a tech talk
python main.py "https://www.youtube.com/watch?v=jNQXAC9IVRw"

# The agent will:
# 1. Analyze video content and extract insights
# 2. Automatically select appropriate tools based on content
# 3. Execute multi-platform workflow (Docs, Slack, Sheets)
# 4. Generate interactive HTML dashboard
# 5. Save results as JSON for further processing
```

## 🔗 Connecting Third-Party Tools via Composio

### Authentication Setup

Our agent uses Composio's tool router for seamless third-party integrations:

```python
# Composio integration in tool_executor.py
from composio import ComposioToolSet

class ToolExecutor:
    def __init__(self):
        self.composio_toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    def execute_google_docs(self, analysis_data):
        # Create intelligent document via Composio
        return self.composio_toolset.execute_action(
            action="googledocs_create_document",
            params={
                "title": f"YouTube Analysis: {analysis_data['title']}",
                "content": self._generate_document_content(analysis_data)
            }
        )
```

### Tool Connection Instructions

1. **Google Workspace Integration**:
   ```bash
   # Visit Composio dashboard to connect Google Apps
   # Get your Google Docs/Sheets tokens
   # Update .env with GOOGLE_DOCS_TOKEN and GOOGLE_SHEETS_TOKEN
   ```

2. **Slack Integration**:
   ```bash  
   # Create Slack App at api.slack.com
   # Get Bot User OAuth Token
   # Update .env with SLACK_BOT_TOKEN and SLACK_CHANNEL
   ```

3. **Testing Connections**:
   ```bash
   python check_tools.py  # Verify all integrations work
   ```

## 🌟 Why This Project is Innovative

### 🧠 Technical Innovation
1. **Autonomous Tool Orchestration**: Agent intelligently selects tools based on content analysis
2. **Multi-Modal Processing**: Combines audio transcription, text analysis, and visual generation  
3. **Real-time Intelligence**: Live processing with immediate cross-platform distribution
4. **Composio Integration Mastery**: Demonstrates advanced usage of tool routing and automation

### 💡 Business Value
1. **10x Productivity**: Reduces video analysis time from hours to minutes
2. **Team Collaboration**: Automatic sharing and documentation across platforms
3. **Knowledge Retention**: Structured insights prevent information loss
4. **Scalable Intelligence**: Handles any video content type with adaptive processing

### 🚀 Composio Showcase Features
- **Dynamic Tool Selection**: Context-aware integration routing
- **Parallel Execution**: Simultaneous tool operations for efficiency  
- **Error Handling**: Graceful fallbacks and retry mechanisms
- **Visual Feedback**: Real-time progress tracking and results display

## 🎯 Key Features Demonstrated

### ✅ Core Agent Capabilities
- [x] YouTube video download and transcription
- [x] Advanced content analysis with sentiment detection
- [x] Autonomous decision-making for tool selection  
- [x] Multi-platform workflow execution
- [x] Interactive dashboard generation

### ✅ Composio Integration Features  
- [x] Google Docs document creation with formatted insights
- [x] Slack notifications with team collaboration features
- [x] Google Sheets data export for analytics
- [x] Error handling and connection management
- [x] Real-time status updates and progress tracking

### ✅ Advanced Intelligence Features
- [x] Content summarization and key point extraction
- [x] Sentiment analysis of video content
- [x] Trend identification and insight generation
- [x] Visual analytics with charts and metrics
- [x] Team collaboration workflows

## 📊 Demo Workflow Example

Input:
```bash
python main.py "https://www.youtube.com/watch?v=tech_conference_talk"
```

Agent Process:
1. **🔍 Content Analysis**: Transcribes video, extracts key insights, analyzes sentiment
2. **🤖 Tool Selection**: Decides to use Google Docs (for documentation) + Slack (for team sharing)  
3. **⚡ Parallel Execution**: Simultaneously creates formatted Google Doc and sends Slack summary
4. **📊 Visual Generation**: Creates interactive HTML dashboard with analytics
5. **💾 Results Storage**: Saves complete workflow results as JSON

Outputs:
- 📄 **Google Doc**: Formatted report with insights, timestamps, and key quotes
- 💬 **Slack Message**: Team notification with summary and action items
- 📊 **Interactive Dashboard**: HTML report with visualizations and metrics
- 📁 **JSON Results**: Complete workflow data for further processing

## 🔧 Project Structure

```
youtube-agent-hackathon/
├── 📁 src/                      # Core agent implementation
│   ├── agents/                  # Multi-agent system
│   │   ├── orchestrator.py      # Main workflow coordinator  
│   │   ├── video_processor.py   # YouTube analysis engine
│   │   ├── decision_engine.py   # Autonomous tool selection
│   │   ├── tool_executor.py     # Composio integrations
│   │   └── visual_demo.py       # Dashboard generator
│   ├── tools/                   # Extended functionality
│   └── utils/                   # Configuration & helpers
├── 📁 tests/                    # Testing infrastructure  
├── 📁 demo_outputs/             # Generated HTML dashboards
├── 🔧 main.py                   # CLI entry point
├── 🔧 requirements.txt          # Python dependencies
├── 📄 README.md                 # This documentation
└── 📄 .env.example              # Environment template
```

## 🏆 Hackathon Submission Highlights

### Why Choose NeuralHackers' YouTube Intelligence Agent:

1. **🎯 Problem-Solution Fit**: Solves real productivity pain points for content teams
2. **🚀 Technical Excellence**: Advanced multi-agent architecture with Composio mastery  
3. **📈 Scalability**: Handles any video content with adaptive intelligence
4. **🤝 Team Collaboration**: Built-in sharing and documentation workflows
5. **📊 Visual Intelligence**: Rich dashboards and analytics beyond basic transcription
6. **⚡ Performance**: Efficient parallel processing with real-time feedback

This project demonstrates production-ready agent orchestration that transforms how teams consume and share video content intelligence.
