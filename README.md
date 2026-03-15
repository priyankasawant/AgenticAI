# 🌱 EcoSmart Squad - Multi-Agent Sustainability Assessment System

## Project Overview

**EcoSmart Squad** is a sophisticated multi-agent AI system that provides comprehensive sustainability assessments of consumer products while detecting and preventing greenwashing. Using the Microsoft Agent Framework and Azure AI services, the system employs specialized AI agents to analyze products across multiple sustainability dimensions and deliver actionable eco-friendly recommendations.

### Problem Solved

**The Greenwashing Crisis**: Consumers face an overwhelming challenge identifying truly sustainable products. Companies exploit eco-awareness through vague marketing claims like "eco-friendly," "natural," or "sustainable" without substantive evidence. EcoSmart Squad solves this by:

- ✅ Providing data-driven sustainability audits for consumer products
- ✅ Detecting greenwashing and misleading environmental claims
- ✅ Recommending genuinely eco-friendly alternatives (Eco-Swap suggestions)
- ✅ Applying human-in-the-loop verification for accuracy and transparency
- ✅ Covering 5 major product categories: Consumer Tech, Food & Beverage, Fashion & Beauty, Household Products, and Toys & Hobbies

---

## Key Features

### 🤖 Multi-Agent Architecture
- **Master Orchestrator**: Routes product queries to appropriate specialist agents
- **5 Specialist Agents**: Each focuses on a specific product category
  - 🖥️ **Tech-Scout**: Consumer electronics, batteries, hardware
  - 🍎 **Pantry-Pro**: Food, beverages, and groceries
  - 👗 **Style-Guide**: Fashion, footwear, and cosmetics
  - 🏠 **Home-Hero**: Household cleaners and home care products
  - 🎮 **Play-Architect**: Toys, games, and hobby crafts
- **Eco-Reviewer**: Audits findings against FTC Green Guides

### 💡 Smart Features
- **Parallel Processing**: Specialists work simultaneously for faster results
- **Proactive Eco-Swap Suggestions**: Recommends alternatives for low-scoring products
- **Greenwashing Detection**: Flags unsubstantiated environmental claims
- **Human-in-the-Loop Approval**: Draft reports reviewed and approved by users before publication
- **Vector Search Integration**: Knowledge retrieval from eco-squad-index database
- **Citation Tracking**: All findings include source verification

### 🎨 User Experience
- **Streamlit Web Interface**: Clean, intuitive chat-based UI with emojis for readability
- **Session Management**: Persistent conversation threads for each user
- **Real-Time Status Updates**: Shows agent activity during analysis
- **Approval Workflow**: Users review and approve sustainability reports before they're published

---

## Technology Stack

### Hero Technologies Used
- **Microsoft Agent Framework**: Core multi-agent orchestration
- **Azure AI Projects & Agents**: Agent creation, management, and execution
- **Azure AI Search**: Vector search with hybrid query capabilities for knowledge retrieval
- **Azure Identity**: Secure authentication via DefaultAzureCredential
- **Python 3.10+**: Backend logic and agent orchestration
- **Streamlit**: Interactive web interface for user interactions

### Key Technologies
- `azure-ai-projects`: Foundational Azure AI project management
- `azure-ai-agents`: Agent creation and management APIs
- `azure-core`: Azure SDK utilities
- `python-dotenv`: Environment configuration management

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Streamlit Web UI                              │
│              (Chat Interface + Human Approval)                   │
└────────────────────────┬────────────────────────────────────────┘
                         │ User Query
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          EcoSmart Orchestrator Agent                             │
│   (Master Agent - Routes & Coordinates Specialists)             │
└────────────────────────┬────────────────────────────────────────┘
         ┌──────────────┬─────────────┬──────────────┬────────────┐
         ▼              ▼             ▼              ▼            ▼
    ┌─────────┐   ┌──────────┐  ┌──────────┐   ┌─────────┐  ┌──────────┐
    │Tech-    │   │Pantry-   │  │Style-    │   │Home-    │  │Play-     │
    │Scout    │   │Pro       │  │Guide     │   │Hero     │  │Architect │
    │         │   │          │  │          │   │         │  │          │
    │Consumer │   │Food &    │  │Fashion & │   │Household│  │Toys &    │
    │Tech     │   │Beverage  │  │Beauty    │   │Products │  │Hobbies   │
    └─────────┘   └──────────┘  └──────────┘   └─────────┘  └──────────┘
         │              │             │              │            │
         └──────────────┴─────────────┴──────────────┴────────────┘
                         │ Parallel Processing
                         ▼
    ┌──────────────────────────────────┐
    │  Azure AI Search (eco-squad-index) │
    │  (Vector + Hybrid Search Engine)   │
    └──────────────────────────────────┘
         │ Search Results
         ▼
    ┌──────────────────────────────────┐
    │    Eco-Reviewer Agent             │
    │  (Greenwashing Detection)         │
    │  (FTC Green Guides Compliance)    │
    └──────────────────────────────────┘
         │ Verified Findings + Eco-Swap Suggestions
         ▼
    ┌──────────────────────────────────┐
    │  Draft Report Generation          │
    │  (Human-in-the-Loop Approval)     │
    └──────────────────────────────────┘
         │ Approved by User
         ▼
    ┌──────────────────────────────────┐
    │  Published Verified Report        │
    └──────────────────────────────────┘
```

### Technology Integration
- **Microsoft Foundry / Azure AI Projects**: Manages agent endpoints and project resources
- **Agent Framework**: Orchestrates multi-agent workflows and communication
- **Azure MCP**: Model Context Protocol integration for structured data handling
- **GitHub Copilot**: Assisted development and code optimization
- **Azure Services**: AI Search, Azure Identity, secure credential management

---

## Project Structure

```
AgenticAI/
├── src/
│   ├── app.py                 # Streamlit UI with chat & approval workflow
│   ├── orchestrator.py        # Agent prompts & orchestrator logic
│   ├── register_squad.py      # Agent registration & initialization
│   └── deploy_agents.py       # Deployment utilities
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in repo)
└── README.md                  # This file
```

---

## Installation & Setup

### Prerequisites
- Python 3.10+
- Azure Account with:
  - Azure AI Services enabled
  - Azure AI Search service
  - Appropriate permissions for creating projects/agents
- Microsoft Foundry project configured

### Step 1: Clone Repository
```bash
git clone <your-github-repo-url>
cd AgenticAI
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv .venv310
source .venv310/bin/activate  # macOS/Linux
# or
.venv310\Scripts\activate     # Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create `.env` file with:
```env
PROJECT_ENDPOINT=<your-azure-ai-project-endpoint>
PROJECT_CONNECTION_STRING=<optional-connection-string>
MODEL_DEPLOYMENT_NAME=gpt-4.1  # or your deployed model name
MANAGER_ID=<will-be-set-after-registration>
AI_SEARCH_CONN_NAME=<your-azure-search-connection-name>
```

### Step 5: Register Agents
```bash
python src/register_squad.py
```
This will output the `MANAGER_ID`. Add it to your `.env` file.

### Step 6: Run Application
```bash
streamlit run src/app.py
```

---

## Usage

### For End Users
1. Open the Streamlit app: `http://localhost:8501`
2. Ask about a product's sustainability: e.g., "How sustainable is the iPhone 15?"
3. Review the generated draft report
4. Approve or reject the report through the human-in-the-loop interface
5. Published report appears in your conversation history

### For Developers
- **Adding a New Specialist Agent**:
  1. Define agent prompt in `orchestrator.py`
  2. Add category routing in `MASTER_ORCHESTRATOR_PROMPT`
  3. Create agent in `register_squad.py`
  
- **Customizing Evaluation Criteria**:
  - Update specialist prompts in `orchestrator.py`
  - Modify knowledge base (`eco-squad-index` in Azure AI Search)

---

## Sustainability Assessment Criteria

Each product receives a **Grade A-F** based on:

### 🏆 Rating Scale
- **Grade A**: Excellent sustainability performance, certified, transparent practices
- **Grade B**: Good environmental practices, some certifications
- **Grade C**: Moderate sustainability efforts, limited transparency
- **Grade D**: Minimal sustainability focus, greenwashing risks
- **Grade E-F**: Poor environmental practices, potential deception

### Evaluation Dimensions
1. **Repairability & Longevity** (for tech)
2. **Carbon Footprint & Emissions** (for food/household)
3. **Ethical Manufacturing & Labor** (for fashion)
4. **Recyclability & Circular Design** (all categories)
5. **Certification & Transparency** (all categories)

---

## Greenwashing Detection

The Eco-Reviewer agent flags claims against FTC Green Guides:

### 🚩 Common Greenwashing Red Flags
- Vague terms: "eco-friendly," "natural," "green" without proof
- Irrelevant claims: Highlighting non-environmental attributes
- No third-party certification
- Hidden trade-offs: Emphasizing one attribute while ignoring others
- Misleading imagery: Using green colors/nature images without substance

---

## Performance & Scalability

- **Response Time**: ~10-30 seconds per product analysis
- **Concurrent Users**: Limited by Azure AI Projects tier (typically 100+)
- **Knowledge Base**: Scalable via Azure AI Search (1M+ documents)
- **Agent Parallelization**: 5 specialists run simultaneously

---

## Team Members

> **Note**: Add Microsoft Learn usernames for all team participants below:

- [Team Member Name] - `Priyanka Sawant`
  priyankasawant59@gmail.com
---

## Key Innovations

🚀 **Why EcoSmart Squad Stands Out**:

1. **Parallel Agent Processing**: Specialists analyze simultaneously, not sequentially
2. **Human-in-the-Loop Design**: Users approve reports before publishing (transparency)
3. **Proactive Recommendations**: Not just critiques—suggests better alternatives
4. **Multi-Domain Expertise**: Single system evaluates across 5+ product categories
5. **Greenwashing Auditing**: Advanced detection beyond simple scoring
6. **Production Architecture**: Built with enterprise-grade Azure services
7. **Knowledge Integration**: Vector search for nuanced product understanding

---

## What's Next

### Future Enhancements
- 📱 Mobile app for iOS/Android
- 🌍 Multi-language support
- 🔔 Price comparison with eco-alternatives
- 📊 Brand sustainability leaderboards
- 🛒 E-commerce integration
- 🔄 Continuous knowledge base updates via crowdsourcing

---

## Code Quality & Best Practices

✅ **Implemented**:
- Environment variable management with `python-dotenv`
- Secure Azure credential handling with `DefaultAzureCredential`
- Session state management in Streamlit
- Error handling for missing endpoints
- Modular agent prompt organization
- Type-safe configurations
- PEP 8 compliant Python code

---

## Troubleshooting

### Agent Registration Fails
```bash
# Verify environment variables
echo $PROJECT_ENDPOINT
echo $AI_SEARCH_CONN_NAME
```

### No Results from AI Search
- Verify `eco-squad-index` exists and is populated
- Check connection name matches Azure AI Search service

### Streamlit Connection Issues
- Ensure `MANAGER_ID` environment variable is set after registration
- Verify Azure credentials with: `az login`

---

## Acknowledgments

- Built with **Microsoft Agent Framework**
- Powered by **Azure AI Services**
- Developed with **GitHub Copilot** assistance
- Sustainability criteria based on FTC Green Guides & scientific research

---

**Last Updated**: March 10, 2026  
**Version**: 1.0.0  
**Status**: Production Ready ✅

---

*EcoSmart Squad - Making Sustainability Transparent, One Product at a Time* 🌱
