"""
Command-line interface for the copywriter engine.
"""

import sys
import os
import argparse
import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from copywriter import CopyWriter
from models import Platform, Tone

def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Automated Copywriting & Tone Transformer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single copy generation
  python main.py -p "AI Assistant" -d "AI-powered productivity tool" -l linkedin -t professional
  
  # Batch processing
  python main.py -b batch_requests.json -o batch_results.json
        """
    )
    
    # Create a mutually exclusive group for single vs batch mode
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "-b", "--batch",
        help="Batch input file (JSON array of requests) - use this OR -p/-d, not both"
    )
    group.add_argument(
        "-p", "--product",
        help="Product name (required for single generation)",
        type=str
    )
    
    # Required only when -p is used
    parser.add_argument(
        "-d", "--description",
        help="Product description (required for single generation)",
        type=str
    )
    
    # Platform selection
    parser.add_argument(
        "-l", "--platform",
        choices=[p.value for p in Platform],
        default="linkedin",
        help="Target platform (default: linkedin)"
    )
    
    # Tone selection
    parser.add_argument(
        "-t", "--tone",
        choices=[t.value for t in Tone],
        default="professional",
        help="Desired tone (default: professional)"
    )
    
    # Generation parameters
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="Creativity level (0.0-1.0, default: 0.7)"
    )
    
    parser.add_argument(
        "--top_p",
        type=float,
        default=0.9,
        help="Nucleus sampling parameter (0.0-1.0, default: 0.9)"
    )
    
    parser.add_argument(
        "--max_length",
        type=int,
        default=200,
        help="Maximum output length in tokens (default: 200)"
    )
    
    # Output options
    parser.add_argument(
        "-o", "--output",
        help="Output file path (JSON format)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    return parser.parse_args()

def validate_args(args):
    """Validate arguments based on mode."""
    if args.batch:
        # Batch mode: -p and -d are not required
        if not os.path.exists(args.batch):
            print(f"❌ Batch file not found: {args.batch}")
            sys.exit(1)
        return True
    else:
        # Single mode: -p and -d are required
        if not args.product:
            print("❌ Error: -p/--product is required for single generation")
            sys.exit(1)
        if not args.description:
            print("❌ Error: -d/--description is required for single generation")
            sys.exit(1)
        return True

def format_output(result: Dict[str, Any]) -> str:
    """Format the output for display."""
    output = []
    output.append("=" * 60)
    output.append(f"📝 COPY GENERATED")
    output.append("=" * 60)
    output.append(f"📱 Platform: {result.get('platform', 'N/A')}")
    output.append(f"🎨 Tone: {result.get('tone', 'N/A')}")
    output.append("=" * 60)
    output.append(f"📰 Headline: {result.get('headline', 'N/A')}")
    output.append("")
    output.append(f"📄 Body:")
    output.append(result.get('body', 'N/A'))
    output.append("")
    if result.get('call_to_action'):
        output.append(f"🎯 Call-to-Action: {result.get('call_to_action')}")
    if result.get('hashtags'):
        output.append(f"🏷️  Hashtags: {' '.join(result.get('hashtags', []))}")
    output.append("=" * 60)
    
    return "\n".join(output)

def main():
    """Main entry point."""
    args = parse_arguments()
    
    # Validate arguments
    validate_args(args)
    
    # Initialize the copywriter
    try:
        writer = CopyWriter(provider="groq")
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        sys.exit(1)
    
    # Handle batch processing
    if args.batch:
        with open(args.batch, 'r') as f:
            batch_requests = json.load(f)
        
        results = writer.generate_batch(batch_requests)
        
        # Save batch results
        output_file = args.output or f"data/generated_copy/batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        writer.save_to_file({'results': results}, output_file)
        
        print(f"✅ Generated {len(results)} copies")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. {result.get('headline', 'Untitled')}")
        
        return
    
    # Generate single copy
    result = writer.generate_copy(
        product_name=args.product,
        product_description=args.description,
        platform=args.platform,
        tone=args.tone,
        temperature=args.temperature,
        top_p=args.top_p,
        max_length=args.max_length
    )
    
    # Check for errors
    if 'error' in result:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)
    
    # Display output
    print(format_output(result))
    
    # Save to file if requested
    if args.output:
        writer.save_to_file(result, args.output)
    
    # Extra debug info
    if args.verbose:
        print("\n📊 Debug Info:")
        print(f"   Temperature: {args.temperature}")
        print(f"   Top_P: {args.top_p}")
        print(f"   Model: {writer.model}")

if __name__ == "__main__":
    main()