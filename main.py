# main.py - UPDATED
import json
import sys
import os
import time
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agents.video_processor import VideoProcessor
from src.agents.orchestrator import WorkflowOrchestrator
from src.agents.visual_demo import VisualDemo  # ADD THIS

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <youtube_url>")
        print("Example: python main.py \"https://www.youtube.com/watch?v=jNQXAC9IVRw\"")
        sys.exit(1)
    
    youtube_url = sys.argv[1]
    
    print("🎬 YouTube Content Intelligence Agent")
    print("🤖 Multi-Tool Autonomous Workflow with VISUAL OUTPUTS")
    print("=" * 60)
    
    try:
        # Step 1: Analyze Content
        print("\n🔍 Step 1: Content Analysis")
        processor = VideoProcessor()
        analysis_result = processor.analyze_youtube_content(youtube_url)
        
        if "error" in analysis_result:
            print("❌ Analysis failed, stopping workflow")
            return
        
        # Step 2: Execute Complete Workflow
        print("\n🔄 Step 2: Multi-Tool Workflow Execution")
        orchestrator = WorkflowOrchestrator()
        workflow_result = orchestrator.execute_complete_workflow(youtube_url, analysis_result)
        
        # Step 3: Create Visual Outputs
        print("\n🎨 Step 3: Creating Visual Demo Outputs")
        visual_demo = VisualDemo()
        visual_files = visual_demo.open_all_visuals(analysis_result, workflow_result)
        
        # Step 4: Save Results
        if workflow_result.get('status') == 'workflow_completed':
            filename = f"workflow_results_{int(time.time())}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(workflow_result, f, indent=2, ensure_ascii=False)
            
            print(f"\n💾 Complete workflow results saved to: {filename}")
            print(f"🎨 Visual outputs created in: demo_outputs/ folder")
            print(f"📁 Files created:")
            for tool, filepath in visual_files.items():
                print(f"   - {tool}: {filepath}")
        
    except Exception as e:
        print(f"❌ Main execution failed: {e}")

if __name__ == "__main__":
    main()