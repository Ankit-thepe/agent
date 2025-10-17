# src/agents/decision_engine.py
import json
from typing import Dict, List
from groq import Groq
from src.utils.config import Config

class DecisionEngine:
    """
    Makes intelligent decisions about which tools to use based on content
    """
    
    def __init__(self):
        self.groq_client = Groq(api_key=Config.GROQ_API_KEY)
    
    def select_tools_based_on_content(self, analysis: Dict) -> List[str]:
        """Intelligently select tools based on content type and analysis"""
        print("🎯 Selecting tools based on content...")
        
        # SAFELY extract values with defaults
        content_type = str(analysis.get('content_type', '')).lower()
        tone = str(analysis.get('tone', '')).lower()
        topics = analysis.get('topics', [])
        
        # Ensure topics is a list of strings
        if topics and isinstance(topics, list):
            topics = [str(topic) for topic in topics]
        else:
            topics = []
        
        print(f"   Content Type: {content_type}")
        print(f"   Tone: {tone}")
        print(f"   Topics: {topics}")
        
        # Base tools for all content types
        selected_tools = []
        
        # Content-type specific tools
        if any(word in content_type for word in ['educational', 'tutorial', 'how-to', 'learning']):
            selected_tools.extend(['google_docs', 'google_sheets', 'content_repurposing'])
            print("📚 Educational content detected: Focusing on documentation")
            
        elif any(word in content_type for word in ['entertainment', 'funny', 'comedy', 'viral', 'music']):
            selected_tools.extend(['slack', 'content_repurposing'])
            print("🎭 Entertainment content detected: Focusing on social sharing")
            
        elif any(word in content_type for word in ['news', 'update', 'current', 'breaking']):
            selected_tools.extend(['slack', 'google_docs'])
            print("📰 News content detected: Focusing on quick dissemination")
            
        elif any(word in content_type for word in ['business', 'marketing', 'strategy', 'finance']):
            selected_tools.extend(['google_docs', 'google_sheets', 'content_repurposing'])
            print("💼 Business content detected: Focusing on structured analysis")
            
        else:
            # Default selection for general content
            selected_tools.extend(['google_docs', 'slack', 'content_repurposing'])
            print("🔍 General content: Using comprehensive toolset")
        
        # Tone-based adjustments
        if any(word in tone for word in ['formal', 'professional', 'academic', 'technical']):
            if 'google_sheets' not in selected_tools:
                selected_tools.append('google_sheets')
            print("💼 Formal tone: Adding structured documentation")
        
        elif any(word in tone for word in ['casual', 'fun', 'entertaining', 'humorous']):
            if 'slack' not in selected_tools:
                selected_tools.append('slack')
            print("😊 Casual tone: Emphasizing social sharing")
        
        # Topic-based adjustments
        business_topics = ['business', 'marketing', 'strategy', 'finance', 'entrepreneur']
        if any(topic.lower() in business_topics for topic in topics if isinstance(topic, str)):
            if 'google_sheets' not in selected_tools:
                selected_tools.append('google_sheets')
            print("📈 Business topics: Adding analytics tracking")
        
        tech_topics = ['technology', 'tech', 'software', 'programming', 'ai', 'coding']
        if any(topic.lower() in tech_topics for topic in topics if isinstance(topic, str)):
            if 'google_docs' not in selected_tools:
                selected_tools.append('google_docs')
            print("💻 Tech topics: Adding detailed documentation")
        
        # Remove duplicates and ensure content_repurposing is always included
        selected_tools = list(set(selected_tools))
        if 'content_repurposing' not in selected_tools:
            selected_tools.append('content_repurposing')
        
        print(f"✅ Selected tools: {selected_tools}")
        return selected_tools
    
    def generate_workflow_strategy(self, analysis: Dict, selected_tools: List[str]) -> Dict:
        """Generate detailed workflow strategy"""
        print("🔄 Generating workflow strategy...")
        
        # Safe data extraction for the prompt
        safe_analysis = {
            "summary": str(analysis.get('summary', '')),
            "content_type": str(analysis.get('content_type', '')),
            "tone": str(analysis.get('tone', '')),
            "topics": analysis.get('topics', []),
            "target_audience": str(analysis.get('target_audience', '')),
            "key_points": analysis.get('key_points', [])
        }
        
        strategy_prompt = f"""
        Based on this content analysis and selected tools, create an execution strategy:
        
        Content Analysis: {json.dumps(safe_analysis, indent=2)}
        Selected Tools: {selected_tools}
        
        Return JSON with:
        - "workflow_steps": array of step-by-step execution plan
        - "expected_outcomes": what each step will achieve
        - "success_metrics": how to measure success
        - "potential_risks": what could go wrong and mitigation
        - "time_estimates": how long each step should take
        
        Be specific and actionable.
        Return ONLY valid JSON.
        """
        
        try:
            response = self.groq_client.chat.completions.create(
                model=Config.GROQ_MODEL,
                messages=[{"role": "user", "content": strategy_prompt}],
                temperature=0.3
            )
            
            content = response.choices[0].message.content.strip()
            
            # Clean JSON
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            strategy = json.loads(content)
            print("✅ Workflow strategy generated!")
            return strategy
            
        except Exception as e:
            print(f"❌ Workflow strategy generation failed: {e}")
            # Return a basic strategy as fallback
            return {
                "workflow_steps": [
                    "1. Analyze YouTube content",
                    "2. Generate content repurposing plan", 
                    "3. Create documentation in Google Docs",
                    "4. Send notification to team via Slack",
                    "5. Update content calendar in Google Sheets"
                ],
                "expected_outcomes": [
                    "Comprehensive content analysis",
                    "Multi-platform repurposing strategy", 
                    "Professional documentation",
                    "Team awareness and engagement",
                    "Organized content scheduling"
                ],
                "success_metrics": [
                    "Analysis quality and depth",
                    "Number of repurposing ideas generated",
                    "Document creation and formatting",
                    "Message delivery confirmation",
                    "Calendar accuracy and completeness"
                ],
                "potential_risks": [
                    "API rate limits - implement retry logic",
                    "Authentication issues - clear error messages",
                    "Content quality - manual review recommended"
                ],
                "time_estimates": {
                    "total_minutes": 15,
                    "analysis_minutes": 5,
                    "execution_minutes": 10
                }
            }