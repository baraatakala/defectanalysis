#!/usr/bin/env python3
"""
Test Enhanced Defect Descriptions
This script tests the new specific description generation system.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_enhanced_descriptions():
    """Test the enhanced defect detection with specific descriptions"""
    
    # Import the enhanced detector
    from ml_defect_detector_enhanced import EnhancedDefectDetector
    
    detector = EnhancedDefectDetector()
    
    # Test content similar to your example
    test_content = """
    Emergency lighting in basement fails to activate during power loss simulation.
    Structural issue identified: column detected in building inspection.
    Corrosion of exposed reinforcement bars at Parking Level B2 due to prolonged water ingress.
    Settlement cracks around column C3, visible both in lobby tiling and overhead slab edge.
    Electrical panel to be serviced; insulation testing and terminal replacement advised.
    Waterproofing consultant to investigate and rectify all basement and roof leakage issues.
    Rising damp noted on ground floor lobby walls (height up to 1.2m).
    Clogged condensate drain lines in multiple flats (Units 703, 710, 715) causing ceiling stains.
    Loose wiring observed in corridor light fixtures at Level 9.
    """
    
    print("🔧 TESTING ENHANCED DEFECT DESCRIPTIONS")
    print("=" * 60)
    
    # Analyze the content
    defects = detector.detect_defects(test_content)
    
    print(f"📊 Analysis Results: {len(defects)} defects detected")
    print("-" * 60)
    
    # Display each defect with enhanced description
    for i, defect in enumerate(defects, 1):
        severity_icon = "🚨" if defect['severity'] == 'critical' else "⚠️" if defect['severity'] == 'high' else "📝"
        
        print(f"{severity_icon} DEFECT #{i}")
        print(f"   Category: {defect['category'].title()}")
        print(f"   Severity: {defect['severity'].upper()}")
        print(f"   Description: {defect['description']}")
        print(f"   Location: {defect['location']}")
        print(f"   Confidence: {defect['confidence']:.1f}%")
        print(f"   Keyword Matched: '{defect['keyword_matched']}'")
        print("-" * 40)
    
    # Test recommendations
    from app import generate_recommendations
    
    # Calculate category and severity distributions
    category_dist = {}
    severity_dist = {}
    
    for defect in defects:
        cat = defect['category']
        sev = defect['severity']
        category_dist[cat] = category_dist.get(cat, 0) + 1
        severity_dist[sev] = severity_dist.get(sev, 0) + 1
    
    recommendations = generate_recommendations(category_dist, severity_dist)
    
    print("💡 ENHANCED RECOMMENDATIONS:")
    print("-" * 60)
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec}")
    
    print("\n✅ Enhanced description test completed!")
    return len(defects)

if __name__ == "__main__":
    try:
        defects_found = test_enhanced_descriptions()
        print(f"\n🎯 SUCCESS: Found {defects_found} defects with enhanced descriptions")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
