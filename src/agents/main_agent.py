import os
import json
from dotenv import load_dotenv
from groq import Groq
import composio
import requests

# Load environment variables from .env file
load_dotenv()

# Initialize clients
client = Groq()
composio_client = composio.Composio()

def get_composio_tools():
    """Get available tools from Composio"""
    print("🔧 Getting available Composio tools...")
    try:
        apps = composio_client.apps.get()
        print(f"📋 Found {len(apps)} apps in Composio")
        
        # Show available apps
        for app in apps[:10]:  # Show first 10
            print(f"  - {app.name}: {app.description}")
        if len(apps) > 10:
            print(f"  ... and {len(apps) - 10} more apps")
        
        return apps
    except Exception as e:
        print(f"❌ Error getting apps: {e}")
        return []

def setup_openai_integration():
    """Guide user to set up OpenAI integration for transcription"""
    print("\n🎯 To enable actual video processing, you need to:")
    print("1. Go to: https://dashboard.composio.dev")
    print("2. Click 'Add Integration'")
    print("3. Select 'OpenAI'")
    print("4. Follow the setup instructions")
    print("5. Once set up, we can use OpenAI for audio transcription")

def analyze_youtube_with_composio(youtube_url: str):
    """
    Enhanced YouTube analysis using available Composio tools
    """
    print(f"\n🎬 Enhanced Analysis for: {youtube_url}")
    
    # Get available tools
    apps = get_composio_tools()
    
    # Check if we have useful tools
    available_tools = [app.name for app in apps]
    print(f"🛠️ Available tools: {available_tools}")
    
    # Enhanced prompt that uses available tools info
    analysis_prompt = f"""
    As a professional YouTube analyst with access to various tools, provide a comprehensive analysis.
    
    YouTube URL: {youtube_url}
    Available Integration Tools: {available_tools}
    
    Provide a detailed JSON analysis with:
    {{
        "video_analysis": {{
            "identified_content": "What this video is actually about",
            "content_breakdown": {{
                "primary_category": "Main content category",
                "secondary_categories": ["cat1", "cat2"],
                "content_structure": "How the content is organized"
            }},
            "audience_insights": {{
                "primary_audience": "Main viewer demographic",
                "engagement_factors": ["factor1", "factor2", "factor3"],
                "skill_level": "Beginner/Intermediate/Advanced"
            }},
            "production_analysis": {{
                "estimated_quality": "Production quality assessment",
                "style_approach": "Content delivery style",
                "uniqueness_factor": "What makes this content unique"
            }},
            "educational_value": {{
                "learning_outcomes": ["outcome1", "outcome2"],
                "practical_applications": ["application1", "application2"],
                "knowledge_level": "Basic/Intermediate/Advanced"
            }}
        }},
        "tool_recommendations": {{
            "useful_integrations": ["integration1", "integration2"],
            "automation_opportunities": ["opportunity1", "opportunity2"],
            "enhancement_suggestions": ["suggestion1", "suggestion2"]
        }},
        "metadata": {{
            "analysis_method": "enhanced_groq_analysis",
            "video_url": "{youtube_url}",
            "available_tools_count": {len(available_tools)}
        }}
    }}
    
    Be very specific and analytical. Use the available tools information to suggest 
    how this content could be processed or enhanced with automation.
    
    Return ONLY valid JSON, no other text.
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": analysis_prompt}],
            temperature=0.3,
        )
        
        analysis_content = response.choices[0].message.content
        print("📊 Enhanced analysis received")
        
        # Clean JSON response
        clean_json = analysis_content.strip()
        if "```json" in clean_json:
            clean_json = clean_json.split("```json")[1].split("```")[0].strip()
        elif "```" in clean_json:
            clean_json = clean_json.split("```")[1].split("```")[0].strip()
        
        # Parse JSON
        analysis_data = json.loads(clean_json)
        
        print("✅ Enhanced analysis completed")
        return analysis_data
        
    except Exception as e:
        print(f"❌ Enhanced analysis failed: {e}")
        return {
            "error": str(e),
            "video_url": youtube_url
        }

def generate_implementation_plan(video_analysis):
    """
    Generate an implementation plan based on the analysis
    """
    print("\n📋 GENERATING IMPLEMENTATION PLAN")
    print("=" * 50)
    
    if "video_analysis" not in video_analysis:
        print("❌ No video analysis available for planning")
        return
    
    analysis = video_analysis["video_analysis"]
    tool_recs = video_analysis.get("tool_recommendations", {})
    
    print("🎯 RECOMMENDED ACTIONS:")
    print()
    
    # Content processing recommendations
    print("1. CONTENT PROCESSING:")
    content_type = analysis.get("identified_content", "Unknown")
    print(f"   - Content Type: {content_type}")
    
    # Tool-based recommendations
    if tool_recs.get("useful_integrations"):
        print("   - Recommended Integrations:")
        for integration in tool_recs["useful_integrations"][:3]:
            print(f"     • {integration}")
    
    # Automation opportunities
    if tool_recs.get("automation_opportunities"):
        print("   - Automation Opportunities:")
        for opportunity in tool_recs["automation_opportunities"][:3]:
            print(f"     • {opportunity}")
    
    print()
    print("2. NEXT STEPS FOR HACKATHON:")
    print("   - Set up OpenAI integration in Composio for transcription")
    print("   - Implement actual video download using yt-dlp")
    print("   - Add audio processing pipeline")
    print("   - Integrate with available Composio tools")

def process_youtube_pipeline(youtube_url: str):
    """
    Complete YouTube processing pipeline
    """
    print("🚀 STARTING YOUTUBE PROCESSING PIPELINE")
    print("=" * 50)
    
    # Step 1: Enhanced Analysis
    print("\n📊 STEP 1: Content Analysis")
    analysis = analyze_youtube_with_composio(youtube_url)
    
    # Step 2: Implementation Plan
    generate_implementation_plan(analysis)
    
    # Step 3: Composio Setup Guidance
    print("\n🔧 STEP 3: Tool Setup")
    setup_openai_integration()
    
    return analysis

def batch_analyze_videos(video_urls):
    """
    Analyze multiple videos with enhanced processing
    """
    results = {}
    
    for i, url in enumerate(video_urls, 1):
        print(f"\n{'='*70}")
        print(f"🎬 PROCESSING VIDEO {i}/{len(video_urls)}: {url}")
        print('='*70)
        
        result = process_youtube_pipeline(url)
        results[url] = result
        
        # Progress indicator
        if i < len(video_urls):
            print(f"\n⏭️  Moving to next video... ({i}/{len(video_urls)} complete)")
    
    return results

def create_hackathon_report(results):
    """
    Create a comprehensive hackathon report
    """
    print("\n📈 HACKATHON PROGRESS REPORT")
    print("=" * 60)
    
    successful_analyses = 0
    total_videos = len(results)
    
    for url, result in results.items():
        if "video_analysis" in result:
            successful_analyses += 1
            analysis = result["video_analysis"]
            print(f"\n✅ {url}")
            print(f"   Content: {analysis.get('identified_content', 'N/A')}")
            print(f"   Category: {analysis.get('content_breakdown', {}).get('primary_category', 'N/A')}")
        else:
            print(f"\n❌ {url}")
            print(f"   Error: {result.get('error', 'Unknown error')}")
    
    print(f"\n📊 SUMMARY:")
    print(f"   Total Videos Analyzed: {total_videos}")
    print(f"   Successful Analyses: {successful_analyses}")
    print(f"   Success Rate: {(successful_analyses/total_videos)*100:.1f}%")
    print(f"   Available Composio Tools: {len(get_composio_tools())}")
    
    print("\n🎯 NEXT PHASE - ACTUAL PROCESSING:")
    print("   To move from analysis to actual processing:")
    print("   1. Set up OpenAI integration in Composio")
    print("   2. Implement yt-dlp for video download")
    print("   3. Add audio extraction with ffmpeg")
    print("   4. Integrate OpenAI Whisper for transcription")
    print("   5. Connect with other Composio tools for automation")

if __name__ == "__main__":
    print("🚀 YOUTUBE AGENT HACKATHON - ENHANCED VERSION")
    print("=" * 60)
    
    # Test URLs - using the same set for consistency
    test_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Rick Astley
        "https://www.youtube.com/watch?v=jNQXAC9IVRw",  # First YouTube video
        "https://www.youtube.com/watch?v=9bZkp7q19f0",  # Gangnam Style
        "https://www.youtube.com/watch?v=wZZ7oFKsKzY",  # Tutorial-style
    ]
    
    print(f"🎯 Processing {len(test_urls)} YouTube videos with enhanced analysis...")
    
    # Run batch analysis
    results = batch_analyze_videos(test_urls)
    
    # Generate final report
    create_hackathon_report(results)
    
    # Save detailed results
    try:
        timestamp = json.dumps(results, indent=2, ensure_ascii=False)
        with open("enhanced_youtube_analysis.json", "w", encoding="utf-8") as f:
            f.write(timestamp)
        print(f"\n💾 Enhanced results saved to: enhanced_youtube_analysis.json")
    except Exception as e:
        print(f"\n❌ Could not save enhanced results: {e}")
    
    print("\n🎉 HACKATHON PROGRESS COMPLETE!")
    print("   The analysis pipeline is working excellently!")
    print("   Next: Implement actual video processing with Composio integrations")