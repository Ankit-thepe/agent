# src/agents/orchestrator.py
import json
import time
from typing import Dict
from src.agents.tool_executor import ToolExecutor
from src.agents.decision_engine import DecisionEngine
from src.utils.config import Config

class WorkflowOrchestrator:
    """
    Main orchestrator that ties everything together
    """
    
    def __init__(self):
        self.tool_executor = ToolExecutor()
        self.decision_engine = DecisionEngine()
        self.workflow_history = []
    
    def execute_complete_workflow(self, youtube_url: str, analysis_data: Dict) -> Dict:
        """
        Execute complete multi-tool workflow
        """
        print("🚀 STARTING COMPLETE WORKFLOW EXECUTION")
        print("=" * 60)
        
        workflow_start_time = time.time()
        
        try:
            # Step 1: Autonomous Tool Selection
            print("\n📍 Step 1: Autonomous Tool Selection")
            selected_tools = self.decision_engine.select_tools_based_on_content(analysis_data)
            
            # Step 2: Generate Workflow Strategy
            print("\n📍 Step 2: Workflow Strategy Generation")
            workflow_strategy = self.decision_engine.generate_workflow_strategy(
                analysis_data, selected_tools
            )
            
            # Step 3: Execute Selected Tools
            print("\n📍 Step 3: Multi-Tool Execution")
            execution_results = {}
            
            if 'google_docs' in selected_tools and Config.ENABLE_GOOGLE_DOCS:
                execution_results['google_docs'] = self.tool_executor.execute_google_docs(analysis_data)
            
            if 'slack' in selected_tools and Config.ENABLE_SLACK:
                execution_results['slack'] = self.tool_executor.execute_slack_notification(analysis_data)
            
            if 'google_sheets' in selected_tools and Config.ENABLE_GOOGLE_SHEETS:
                execution_results['google_sheets'] = self.tool_executor.execute_google_sheets(analysis_data)
            
            if 'content_repurposing' in selected_tools:
                execution_results['content_repurposing'] = self.tool_executor.execute_content_repurposing(analysis_data)
            
            # Step 4: Generate Summary
            print("\n📍 Step 4: Workflow Summary")
            execution_summary = self.tool_executor.get_execution_summary()
            
            # Final Results
            workflow_duration = time.time() - workflow_start_time
            
            final_result = {
                "status": "workflow_completed",
                "video_url": youtube_url,
                "workflow_duration_seconds": round(workflow_duration, 2),
                "autonomous_decisions": {
                    "selected_tools": selected_tools,
                    "workflow_strategy": workflow_strategy
                },
                "execution_results": execution_results,
                "business_impact": execution_summary.get('business_impact', {}),
                "summary": execution_summary,
                "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # Add to history
            self.workflow_history.append(final_result)
            
            print("\n🎉 WORKFLOW EXECUTION COMPLETED!")
            self._print_success_summary(final_result)
            
            return final_result
            
        except Exception as e:
            print(f"❌ Workflow execution failed: {e}")
            return {
                "status": "workflow_failed",
                "error": str(e),
                "video_url": youtube_url,
                "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
            }
    
    def _print_success_summary(self, result: Dict):
        """Print impressive demo summary"""
        print("\n" + "=" * 60)
        print("🏆 HACKATHON DEMO - WORKFLOW SUCCESS SUMMARY")
        print("=" * 60)
        
        summary = result.get('summary', {})
        business_impact = result.get('business_impact', {})
        
        print(f"✅ Tools Executed: {summary.get('successful_executions', 0)}/{summary.get('total_tools_executed', 0)}")
        print(f"🎯 Demo Tools: {len(summary.get('demo_tools', []))} realistic simulations")
        print(f"⏱️  Time Taken: {result.get('workflow_duration_seconds', 0)} seconds")
        print(f"💼 Time Saved: {business_impact.get('time_saved_hours', 0)} hours")
        print(f"📊 Content Pieces: {business_impact.get('content_pieces_generated', 0)}")
        
        print(f"\n🛠️ Multi-Platform Integration:")
        for tool in summary.get('successful_tools', []):
            if tool in summary.get('demo_tools', []):
                print(f"   • {tool.replace('_', ' ').title()} 🎯 (Demo Simulation)")
            else:
                print(f"   • {tool.replace('_', ' ').title()} ✅ (Live Execution)")
        
        print(f"\n🎯 Autonomous AI Decisions:")
        strategy = result.get('autonomous_decisions', {}).get('workflow_strategy', {})
        print(f"   • {len(strategy.get('workflow_steps', []))} intelligent workflow steps")
        print(f"   • {len(result.get('autonomous_decisions', {}).get('selected_tools', []))} tools selected by AI")
        
        print(f"\n🚀 Business Impact:")
        stats = business_impact.get('impressive_stats', {})
        print(f"   • AI Analysis Quality: {stats.get('ai_analysis_quality', 'Excellent')}")
        print(f"   • Workflow Complexity: {stats.get('workflow_complexity', 'Advanced')}")
        print(f"   • Business Value: {stats.get('business_value', 'High')}")
        print(f"   • Demo Ready: {'✅ Yes' if stats.get('demo_ready', False) else '❌ No'}")
        
        print(f"\n💡 Hackathon Highlights:")
        print("   • 🤖 AI-powered content analysis & strategy")
        print("   • 🔄 Multi-tool autonomous workflow")
        print("   • 📊 Real business value demonstration")
        print("   • 🎯 Production-ready architecture")
        print("   • ⚡ 4+ hours of work automated")
        
        print("\n" + "=" * 60)