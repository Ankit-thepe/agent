# tests/test_pipeline.py
import sys
import os
import json

# Add the parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.video_processor import VideoProcessor

def test_pipeline():
    """Test the video processing pipeline"""
    
    test_urls = [
        "https://www.youtube.com/watch?v=jNQXAC9IVRw",  # First YouTube video
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Rick Astley
    ]
    
    processor = VideoProcessor()
    
    for i, url in enumerate(test_urls, 1):
        print(f"\n🎬 TEST {i}/{len(test_urls)}: {url}")
        print("=" * 70)
        
        result = processor.process_video_pipeline(url)
        
        print(f"\n📊 RESULTS:")
        print("-" * 40)
        
        if result.get("status") == "success":
            print("✅ SUCCESS")
            analysis = result.get("analysis", {})
            repurposing = result.get("repurposing", {})
            
            print(f"📄 Summary: {analysis.get('summary', 'N/A')[:150]}...")
            print(f"🏷️  Topics: {', '.join(analysis.get('topics', ['N/A']))}")
            print(f"🎯 Audience: {analysis.get('target_audience', 'N/A')}")
            print(f"📝 Transcription: {result.get('transcription_length', 0)} chars")
            print(f"🛠️  Available tools: {len(result.get('available_tools', []))}")
            print(f"🔧 Pipeline steps: {result.get('pipeline_steps', [])}")
            
            if 'blog_post_idea' in repurposing:
                print(f"📝 Blog idea: {repurposing.get('blog_post_idea', 'N/A')[:100]}...")
            
        else:
            print("❌ COMPLETED WITH ISSUES")
            print(f"Error: {result.get('error', 'Unknown')}")
            print(f"Available tools: {result.get('available_tools', [])}")
        
        # Save individual result
        filename = f"test_result_{i}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved to: {filename}")
        
        print("\n" + "=" * 70)

if __name__ == "__main__":
    test_pipeline()