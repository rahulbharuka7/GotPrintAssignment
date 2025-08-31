"""
Test Cases and Demonstrations for GotPrint AI Assistant

This module contains test cases for validating the multi-agent workflow
and provides examples of expected outputs.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from crew import GotPrintCrew

def test_bakery_flyer():
    """Test case for bakery flyer as specified in the assignment."""
    print("🧪 Testing Bakery Flyer Case")
    print("="*50)
    
    crew = GotPrintCrew()
    
    inputs = {
        "user_input": "I need a flyer for my new bakery in Mumbai"
    }
    
    try:
        result = crew.kickoff(inputs=inputs)
        print("✅ Bakery flyer test completed successfully")
        return result
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return None

def test_yoga_poster():
    """Test case for yoga poster as specified in the assignment."""
    print("🧪 Testing Yoga Poster Case")
    print("="*50)
    
    crew = GotPrintCrew()
    
    inputs = {
        "user_input": "I want a print-ready poster for my yoga classes in Pune."
    }
    
    try:
        result = crew.kickoff(inputs=inputs)
        print("✅ Yoga poster test completed successfully")
        return result
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return None

def test_eco_friendly_brochure():
    """Test case for eco-friendly brochure as specified in the assignment."""
    print("🧪 Testing Eco-Friendly Brochure Case")
    print("="*50)
    
    crew = GotPrintCrew()
    
    inputs = {
        "user_input": "I need a brochure for my startup that makes eco-friendly kitchen products for Indian homes."
    }
    
    try:
        result = crew.kickoff(inputs=inputs)
        print("✅ Eco-friendly brochure test completed successfully")
        return result
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return None

def run_all_tests():
    """Run all test cases and generate reports."""
    print("🚀 Running GotPrint AI Assistant Test Suite")
    print("="*60)
    
    test_cases = [
        ("Bakery Flyer", test_bakery_flyer),
        ("Yoga Poster", test_yoga_poster),
        ("Eco-Friendly Brochure", test_eco_friendly_brochure)
    ]
    
    results = {}
    
    for test_name, test_function in test_cases:
        print(f"\n📋 Running: {test_name}")
        print("-" * 40)
        
        try:
            result = test_function()
            results[test_name] = result
            
            # Save individual test result
            filename = f"test_result_{test_name.lower().replace(' ', '_')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"GotPrint AI Assistant - Test Result\n")
                f.write(f"Test Case: {test_name}\n")
                f.write("="*50 + "\n\n")
                f.write(str(result) if result else "Test failed")
            
            print(f"💾 Result saved to: {filename}")
            
        except Exception as e:
            print(f"❌ Test {test_name} failed with error: {str(e)}")
            results[test_name] = None
    
    # Generate summary report
    print("\n📊 Test Summary")
    print("="*30)
    
    passed = sum(1 for result in results.values() if result is not None)
    total = len(results)
    
    print(f"✅ Passed: {passed}/{total}")
    print(f"❌ Failed: {total - passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed successfully!")
    else:
        print("⚠️ Some tests failed. Check individual results.")
    
    return results

if __name__ == "__main__":
    # Run specific test or all tests
    import argparse
    
    parser = argparse.ArgumentParser(description="Run GotPrint AI Assistant tests")
    parser.add_argument(
        "--test", 
        choices=["bakery", "yoga", "eco", "all"], 
        default="all",
        help="Specific test to run"
    )
    
    args = parser.parse_args()
    
    if args.test == "bakery":
        test_bakery_flyer()
    elif args.test == "yoga":
        test_yoga_poster()
    elif args.test == "eco":
        test_eco_friendly_brochure()
    else:
        run_all_tests()