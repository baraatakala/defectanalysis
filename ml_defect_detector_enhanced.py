"""
Enhanced ML Defect Detector for Building Survey Analysis
This module provides advanced AI-enhanced defect detection with improved accuracy.

Key Improvements:
1. Contextual analysis with sentence boundaries
2. Severity scoring with weighted indicators
3. Confidence calibration with multiple factors
4. Advanced NLP preprocessing
5. Location extraction with improved patterns
6. Cross-category validation
7. Temporal pattern recognition
"""

import re
import json
import math
from typing import List, Dict, Any, Tuple, Set
import logging
from collections import Counter, defaultdict
from datetime import datetime

logger = logging.getLogger(__name__)

class EnhancedDefectDetector:
    """
    Enhanced ML defect detector with improved accuracy and contextual understanding.
    """
    
    def __init__(self):
        """Initialize the enhanced detector with advanced pattern matching."""
        self.defect_patterns = self._initialize_enhanced_patterns()
        self.location_patterns = self._initialize_location_patterns()
        self.context_patterns = self._initialize_context_patterns()
        self.severity_weights = self._initialize_severity_weights()
        self.confidence_calibration = self._initialize_confidence_calibration()
        
        # Statistical tracking for accuracy improvement
        self.detection_stats = defaultdict(int)
        self.confidence_history = []
        
        logger.info("EnhancedDefectDetector initialized with advanced patterns")
    
    def _initialize_enhanced_patterns(self) -> Dict[str, Dict]:
        """Initialize enhanced defect patterns with contextual information."""
        return {
            'structural': {
                'primary_keywords': [
                    'structural failure', 'foundation crack', 'load bearing damage',
                    'column failure', 'beam deflection', 'wall instability'
                ],
                'secondary_keywords': [
                    'crack', 'fracture', 'settlement', 'subsidence', 'structural damage',
                    'foundation issues', 'load bearing', 'structural defect', 'collapse',
                    'beam damage', 'column damage', 'wall crack', 'ceiling crack',
                    'building movement', 'structural weakness', 'support failure'
                ],
                'context_enhancers': [
                    'significant', 'major', 'extensive', 'severe', 'critical',
                    'widespread', 'progressive', 'active', 'growing', 'expanding'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['collapse', 'structural failure', 'immediate danger', 'unsafe', 'critical failure'],
                        'context': ['imminent', 'emergency', 'evacuation', 'dangerous'],
                        'weight': 5.0
                    },
                    'high': {
                        'keywords': ['major crack', 'significant damage', 'load bearing', 'structural defect'],
                        'context': ['substantial', 'serious', 'concerning', 'notable'],
                        'weight': 4.0
                    },
                    'medium': {
                        'keywords': ['minor crack', 'hairline crack', 'cosmetic crack', 'surface crack'],
                        'context': ['moderate', 'noticeable', 'visible', 'apparent'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['surface crack', 'paint crack', 'superficial'],
                        'context': ['minor', 'slight', 'small', 'negligible'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['hairline paint crack', 'cosmetic surface crack'],
                'confidence_boost': 1.2  # Structural issues are critical
            },
            'moisture': {
                'primary_keywords': [
                    'water damage', 'active leak', 'water ingress', 'flooding',
                    'mold growth', 'structural moisture', 'water penetration'
                ],
                'secondary_keywords': [
                    'leak', 'moisture', 'damp', 'mold', 'mould', 'water stain',
                    'condensation', 'humidity', 'wet rot', 'dry rot', 'roof leak',
                    'plumbing leak', 'basement flooding', 'water marks', 'dampness'
                ],
                'context_enhancers': [
                    'persistent', 'ongoing', 'recurring', 'chronic', 'extensive',
                    'widespread', 'significant', 'substantial', 'active'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['flooding', 'major leak', 'structural water damage', 'severe mold'],
                        'context': ['extensive', 'throughout', 'widespread', 'severe'],
                        'weight': 5.0
                    },
                    'high': {
                        'keywords': ['active leak', 'significant moisture', 'mold growth', 'water damage'],
                        'context': ['active', 'ongoing', 'persistent', 'substantial'],
                        'weight': 4.0
                    },
                    'medium': {
                        'keywords': ['minor leak', 'dampness', 'condensation', 'moisture'],
                        'context': ['occasional', 'intermittent', 'moderate'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['minor moisture', 'slight dampness', 'humidity'],
                        'context': ['slight', 'minor', 'minimal'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['normal condensation', 'expected moisture'],
                'confidence_boost': 1.1
            },
            'electrical': {
                'primary_keywords': [
                    'electrical fire risk', 'exposed wiring', 'electrical failure',
                    'power system fault', 'electrical hazard', 'circuit failure'
                ],
                'secondary_keywords': [
                    'electrical', 'wiring', 'circuit', 'outlet', 'switch',
                    'electrical system', 'power', 'voltage', 'electrical fault',
                    'electrical issue', 'electrical problem', 'electrical defect'
                ],
                'context_enhancers': [
                    'faulty', 'dangerous', 'exposed', 'damaged', 'unsafe',
                    'non-compliant', 'hazardous', 'defective'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['electrical fire risk', 'exposed live wires', 'electrical hazard'],
                        'context': ['dangerous', 'hazardous', 'unsafe', 'risk'],
                        'weight': 5.0
                    },
                    'high': {
                        'keywords': ['faulty wiring', 'electrical fault', 'non-compliant'],
                        'context': ['significant', 'major', 'serious'],
                        'weight': 4.0
                    },
                    'medium': {
                        'keywords': ['electrical issue', 'wiring problem'],
                        'context': ['moderate', 'noticeable'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['minor electrical', 'switch issue'],
                        'context': ['minor', 'small'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['normal electrical wear'],
                'confidence_boost': 1.3  # Electrical issues are safety-critical
            },
            'hvac': {
                'primary_keywords': [
                    'hvac failure', 'ventilation problem', 'air quality issue',
                    'heating system fault', 'cooling system failure'
                ],
                'secondary_keywords': [
                    'hvac', 'heating', 'cooling', 'ventilation', 'air conditioning',
                    'air quality', 'temperature control', 'airflow', 'ductwork',
                    'hvac system', 'climate control'
                ],
                'context_enhancers': [
                    'inadequate', 'inefficient', 'malfunctioning', 'poor',
                    'insufficient', 'faulty', 'blocked', 'damaged'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['hvac failure', 'no heating', 'no cooling', 'system failure'],
                        'context': ['complete', 'total', 'system-wide'],
                        'weight': 4.0
                    },
                    'high': {
                        'keywords': ['poor ventilation', 'inadequate heating', 'air quality issue'],
                        'context': ['significant', 'substantial', 'notable'],
                        'weight': 3.0
                    },
                    'medium': {
                        'keywords': ['inefficient hvac', 'temperature issues'],
                        'context': ['moderate', 'some'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['minor hvac', 'slight temperature'],
                        'context': ['minor', 'slight'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['normal hvac maintenance'],
                'confidence_boost': 1.0
            },
            'plumbing': {
                'primary_keywords': [
                    'plumbing failure', 'pipe burst', 'sewage backup',
                    'water pressure loss', 'plumbing leak'
                ],
                'secondary_keywords': [
                    'plumbing', 'pipe', 'drainage', 'water pressure', 'plumbing system',
                    'water supply', 'sewage', 'drainage system', 'pipe leak',
                    'water flow', 'plumbing defect'
                ],
                'context_enhancers': [
                    'blocked', 'damaged', 'leaking', 'broken', 'faulty',
                    'inadequate', 'poor', 'insufficient', 'backed up'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['pipe burst', 'sewage backup', 'major leak'],
                        'context': ['severe', 'major', 'emergency'],
                        'weight': 4.0
                    },
                    'high': {
                        'keywords': ['plumbing leak', 'drainage problem', 'pressure loss'],
                        'context': ['significant', 'substantial'],
                        'weight': 3.0
                    },
                    'medium': {
                        'keywords': ['minor leak', 'slow drainage'],
                        'context': ['moderate', 'noticeable'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['minor plumbing', 'slight pressure'],
                        'context': ['minor', 'slight'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['normal plumbing maintenance'],
                'confidence_boost': 1.0
            },
            'safety': {
                'primary_keywords': [
                    'safety hazard', 'fire risk', 'safety violation',
                    'dangerous condition', 'safety concern', 'code violation'
                ],
                'secondary_keywords': [
                    'safety', 'fire', 'emergency', 'hazard', 'dangerous',
                    'unsafe', 'risk', 'safety issue', 'safety problem',
                    'fire safety', 'emergency exit', 'safety equipment'
                ],
                'context_enhancers': [
                    'immediate', 'urgent', 'critical', 'dangerous', 'hazardous',
                    'unsafe', 'non-compliant', 'violation'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': ['immediate danger', 'fire risk', 'safety hazard'],
                        'context': ['immediate', 'urgent', 'critical'],
                        'weight': 5.0
                    },
                    'high': {
                        'keywords': ['safety violation', 'dangerous condition'],
                        'context': ['significant', 'serious'],
                        'weight': 4.0
                    },
                    'medium': {
                        'keywords': ['safety concern', 'potential risk'],
                        'context': ['moderate', 'potential'],
                        'weight': 2.0
                    },
                    'low': {
                        'keywords': ['minor safety', 'safety maintenance'],
                        'context': ['minor', 'routine'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['routine safety check'],
                'confidence_boost': 1.4  # Safety issues are highest priority
            },
            'cosmetic': {
                'primary_keywords': [
                    'cosmetic damage', 'aesthetic issue', 'appearance problem',
                    'visual defect', 'surface damage'
                ],
                'secondary_keywords': [
                    'paint', 'decoration', 'cosmetic', 'appearance', 'aesthetic',
                    'surface damage', 'wear and tear', 'scratches', 'scuffs',
                    'discoloration', 'fading', 'surface defect', 'visual'
                ],
                'context_enhancers': [
                    'extensive', 'significant', 'noticeable', 'widespread',
                    'substantial', 'obvious', 'prominent'
                ],
                'severity_indicators': {
                    'critical': {
                        'keywords': [],  # Cosmetic issues rarely critical
                        'context': [],
                        'weight': 0.0
                    },
                    'high': {
                        'keywords': ['extensive cosmetic damage'],
                        'context': ['extensive', 'widespread'],
                        'weight': 2.0
                    },
                    'medium': {
                        'keywords': ['significant cosmetic damage', 'noticeable wear'],
                        'context': ['significant', 'noticeable'],
                        'weight': 1.5
                    },
                    'low': {
                        'keywords': ['paint wear', 'minor scratches', 'cosmetic issue'],
                        'context': ['minor', 'slight', 'surface'],
                        'weight': 1.0
                    }
                },
                'exclusion_patterns': ['normal wear and tear'],
                'confidence_boost': 0.8  # Cosmetic issues less critical
            }
        }
    
    def _initialize_location_patterns(self) -> List[str]:
        """Initialize enhanced location extraction patterns."""
        return [
            r'(?:in|at|on|near|around|within|throughout|inside|outside|above|below|beside|adjacent to|next to)\s+the\s+([^,.!?;]{1,40})',
            r'(?:located|found|observed|noted|present|visible|evident)\s+(?:in|at|on|near)\s+(?:the\s+)?([^,.!?;]{1,40})',
            r'(?:room|area|space|zone|section|part|portion)\s*:\s*([^,.!?;]{1,40})',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:room|area|floor|level|section)',
            r'(?:first|second|third|ground|basement|top|upper|lower)\s+floor\s+([^,.!?;]{1,30})',
            r'([^,.!?;]{1,30})\s+(?:wall|ceiling|floor|surface|area)'
        ]
    
    def _initialize_context_patterns(self) -> Dict[str, List[str]]:
        """Initialize context analysis patterns."""
        return {
            'urgency': [
                'immediate', 'urgent', 'emergency', 'critical', 'dangerous',
                'hazardous', 'unsafe', 'risk', 'threat', 'concern'
            ],
            'extent': [
                'widespread', 'extensive', 'throughout', 'multiple', 'numerous',
                'several', 'various', 'many', 'significant', 'substantial'
            ],
            'progression': [
                'growing', 'expanding', 'increasing', 'worsening', 'deteriorating',
                'progressive', 'active', 'ongoing', 'continuing', 'persistent'
            ],
            'temporal': [
                'recent', 'new', 'old', 'existing', 'historical', 'previous',
                'current', 'ongoing', 'past', 'future'
            ]
        }
    
    def _initialize_severity_weights(self) -> Dict[str, float]:
        """Initialize severity weighting system."""
        return {
            'critical': 5.0,
            'high': 4.0,
            'medium': 2.0,
            'low': 1.0
        }
    
    def _initialize_confidence_calibration(self) -> Dict[str, float]:
        """Initialize confidence calibration factors."""
        return {
            'keyword_match_primary': 1.5,
            'keyword_match_secondary': 1.0,
            'context_boost': 0.3,
            'location_found': 0.2,
            'severity_alignment': 0.2,
            'sentence_completeness': 0.1,
            'text_quality': 0.1
        }
    
    def detect_defects(self, text: str, context: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Enhanced defect detection with improved accuracy.
        
        Args:
            text: Input text from building survey report
            context: Additional context information (optional)
            
        Returns:
            List of detected defects with enhanced metadata
        """
        if not text or len(text.strip()) < 10:
            logger.warning("Text too short for meaningful analysis")
            return []
        
        start_time = datetime.now()
        logger.info(f"Analyzing text of length: {len(text)} characters")
        
        # Enhanced preprocessing
        processed_text = self._advanced_preprocessing(text)
        
        # Sentence-level analysis
        sentences = self._extract_sentences(processed_text)
        
        # Detect defects with enhanced logic
        all_defects = []
        for sentence in sentences:
            sentence_defects = self._analyze_sentence(sentence)
            all_defects.extend(sentence_defects)
        
        # Post-processing and validation
        validated_defects = self._validate_and_enhance_defects(all_defects, processed_text, context)
        
        # Update statistics
        processing_time = (datetime.now() - start_time).total_seconds()
        self._update_detection_stats(validated_defects, processing_time)
        
        logger.info(f"Detected {len(validated_defects)} defects in {processing_time:.2f}s")
        return validated_defects
    
    def _advanced_preprocessing(self, text: str) -> str:
        """Enhanced text preprocessing for better accuracy."""
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Fix common OCR errors and typos
        corrections = {
            r'\bstructual\b': 'structural',
            r'\belectical\b': 'electrical',
            r'\bmoisure\b': 'moisture',
            r'\bcrack([s]?)\b': r'crack\1',
            r'\bdamp([ness]?)\b': r'damp\1',
            r'\bleak([s]?|age|ing)?\b': r'leak\1'
        }
        
        for pattern, replacement in corrections.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
        
        return text.strip()
    
    def _extract_sentences(self, text: str) -> List[str]:
        """Extract sentences with improved boundary detection."""
        # Split on sentence boundaries
        sentences = re.split(r'[.!?]+\s+', text)
        
        # Clean and filter sentences
        clean_sentences = []
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20:  # Minimum sentence length
                clean_sentences.append(sentence)
        
        return clean_sentences
    
    def _analyze_sentence(self, sentence: str) -> List[Dict[str, Any]]:
        """Analyze individual sentence for defects."""
        sentence_lower = sentence.lower()
        detected_defects = []
        
        for category, pattern_data in self.defect_patterns.items():
            # Check for exclusion patterns first
            if any(exclusion in sentence_lower for exclusion in pattern_data.get('exclusion_patterns', [])):
                continue
            
            defect = self._detect_category_defect(sentence, sentence_lower, category, pattern_data)
            if defect:
                detected_defects.append(defect)
        
        return detected_defects
    
    def _detect_category_defect(self, sentence: str, sentence_lower: str, 
                               category: str, pattern_data: Dict) -> Dict[str, Any]:
        """Detect defect in specific category with enhanced logic."""
        # Check primary keywords first (higher confidence)
        matched_keyword = None
        is_primary_match = False
        
        for keyword in pattern_data.get('primary_keywords', []):
            if keyword.lower() in sentence_lower:
                matched_keyword = keyword
                is_primary_match = True
                break
        
        # Check secondary keywords if no primary match
        if not matched_keyword:
            for keyword in pattern_data.get('secondary_keywords', []):
                if keyword.lower() in sentence_lower:
                    matched_keyword = keyword
                    break
        
        if not matched_keyword:
            return None
        
        # Enhanced defect creation
        return self._create_enhanced_defect(
            sentence, sentence_lower, category, matched_keyword, 
            pattern_data, is_primary_match
        )
    
    def _create_enhanced_defect(self, sentence: str, sentence_lower: str,
                               category: str, keyword: str, pattern_data: Dict,
                               is_primary_match: bool) -> Dict[str, Any]:
        """Create enhanced defect object with improved confidence scoring."""
        
        # Enhanced severity determination
        severity, severity_confidence = self._determine_enhanced_severity(
            sentence_lower, pattern_data['severity_indicators']
        )
        
        # Enhanced location extraction
        location = self._extract_enhanced_location(sentence)
        
        # Advanced confidence calculation
        confidence = self._calculate_enhanced_confidence(
            sentence, sentence_lower, category, keyword, pattern_data,
            is_primary_match, severity_confidence, location
        )
        
        # Skip very low confidence detections
        if confidence < 0.5:
            return None
        
        # Context analysis
        context_info = self._analyze_context(sentence_lower)
        
        defect = {
            'category': category,
            'severity': severity,
            'description': self._create_specific_description(sentence, category, keyword, location, severity),
            'location': location,
            'confidence': round(confidence, 3),
            'keyword_matched': keyword,
            'is_primary_match': is_primary_match,
            'severity_confidence': round(severity_confidence, 3),
            'context_analysis': context_info,
            'detection_method': 'enhanced_ml',
            'timestamp': datetime.now().isoformat()
        }
        
        return defect
    
    def _determine_enhanced_severity(self, text: str, 
                                   severity_indicators: Dict) -> Tuple[str, float]:
        """Enhanced severity determination with confidence scoring."""
        severity_scores = {}
        
        for severity_level, indicators in severity_indicators.items():
            score = 0.0
            matches = 0
            
            # Check keywords
            for keyword in indicators.get('keywords', []):
                if keyword.lower() in text:
                    score += indicators['weight']
                    matches += 1
            
            # Check context
            for context in indicators.get('context', []):
                if context.lower() in text:
                    score += indicators['weight'] * 0.5
                    matches += 1
            
            if matches > 0:
                severity_scores[severity_level] = score / max(matches, 1)
        
        if not severity_scores:
            return 'medium', 0.5
        
        # Find best severity match
        best_severity = max(severity_scores.items(), key=lambda x: x[1])
        confidence = min(best_severity[1] / 5.0, 1.0)  # Normalize to 0-1
        
        return best_severity[0], confidence
    
    def _extract_enhanced_location(self, text: str) -> str:
        """Enhanced location extraction with multiple patterns."""
        locations = []
        
        for pattern in self.location_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            locations.extend(matches)
        
        if locations:
            # Clean and return best location match
            cleaned_locations = [self._clean_location(loc) for loc in locations]
            # Return the longest, most descriptive location
            best_location = max(cleaned_locations, key=len)
            return best_location[:50]  # Limit length
        
        return "location not specified"
    
    def _clean_location(self, location: str) -> str:
        """Clean extracted location text."""
        # Remove common prefixes/suffixes
        location = re.sub(r'^(the|a|an)\s+', '', location, flags=re.IGNORECASE)
        location = re.sub(r'\s+(area|room|space|zone)$', '', location, flags=re.IGNORECASE)
        return location.strip()
    
    def _calculate_enhanced_confidence(self, sentence: str, sentence_lower: str,
                                     category: str, keyword: str, pattern_data: Dict,
                                     is_primary_match: bool, severity_confidence: float,
                                     location: str) -> float:
        """Calculate enhanced confidence score with multiple factors."""
        
        base_confidence = 0.7 if is_primary_match else 0.5
        
        # Category-specific boost
        category_boost = pattern_data.get('confidence_boost', 1.0)
        
        # Context enhancement
        context_boost = self._calculate_context_boost(sentence_lower)
        
        # Location boost
        location_boost = 0.1 if location != "location not specified" else 0.0
        
        # Severity alignment boost
        severity_boost = severity_confidence * 0.2
        
        # Sentence quality boost
        quality_boost = self._calculate_quality_boost(sentence)
        
        # Keyword density (avoid over-matching)
        keyword_density = sentence_lower.count(keyword.lower()) / len(sentence.split())
        density_penalty = max(0, (keyword_density - 0.1) * 0.5)  # Penalize over-matching
        
        # Calculate final confidence
        confidence = (
            base_confidence * category_boost +
            context_boost +
            location_boost +
            severity_boost +
            quality_boost -
            density_penalty
        )
        
        return min(max(confidence, 0.0), 1.0)  # Clamp to 0-1
    
    def _calculate_context_boost(self, text: str) -> float:
        """Calculate boost based on context indicators."""
        boost = 0.0
        
        for context_type, indicators in self.context_patterns.items():
            matches = sum(1 for indicator in indicators if indicator in text)
            if matches > 0:
                boost += min(matches * 0.05, 0.2)  # Cap boost per context type
        
        return min(boost, 0.3)  # Overall cap
    
    def _calculate_quality_boost(self, sentence: str) -> float:
        """Calculate boost based on sentence quality indicators."""
        boost = 0.0
        
        # Length-based quality (not too short, not too long)
        length = len(sentence.split())
        if 10 <= length <= 50:
            boost += 0.05
        
        # Proper capitalization
        if sentence[0].isupper():
            boost += 0.02
        
        # Complete sentences (ends with punctuation)
        if sentence.rstrip()[-1] in '.!?':
            boost += 0.03
        
        return boost
    
    def _analyze_context(self, text: str) -> Dict[str, Any]:
        """Analyze context indicators in the text."""
        context_info = {}
        
        for context_type, indicators in self.context_patterns.items():
            matches = [ind for ind in indicators if ind in text]
            if matches:
                context_info[context_type] = matches[:3]  # Limit to first 3 matches
        
        return context_info
    
    def _validate_and_enhance_defects(self, defects: List[Dict[str, Any]], 
                                     full_text: str, context: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Validate and enhance detected defects."""
        if not defects:
            return []
        
        # Remove duplicates while preserving highest confidence
        unique_defects = self._remove_duplicates(defects)
        
        # Cross-reference validation
        validated_defects = self._cross_validate_defects(unique_defects, full_text)
        
        # Sort by confidence and severity
        validated_defects.sort(
            key=lambda x: (self.severity_weights.get(x['severity'], 0), x['confidence']),
            reverse=True
        )
        
        # Add summary statistics
        for i, defect in enumerate(validated_defects):
            defect['detection_rank'] = i + 1
            defect['relative_confidence'] = defect['confidence'] / max(d['confidence'] for d in validated_defects)
        
        return validated_defects
    
    def _remove_duplicates(self, defects: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate detections, keeping highest confidence."""
        unique_defects = {}
        
        for defect in defects:
            key = f"{defect['category']}_{defect['location'][:20]}"
            
            if key not in unique_defects or defect['confidence'] > unique_defects[key]['confidence']:
                unique_defects[key] = defect
        
        return list(unique_defects.values())
    
    def _cross_validate_defects(self, defects: List[Dict[str, Any]], full_text: str) -> List[Dict[str, Any]]:
        """Cross-validate defects for consistency."""
        validated = []
        
        for defect in defects:
            # Additional validation logic here
            # For now, pass through all defects
            validated.append(defect)
        
        return validated
    
    def _create_specific_description(self, sentence: str, category: str, keyword: str, location: str, severity: str) -> str:
        """Create specific, professional defect descriptions based on context and keywords."""
        
        # Clean the original sentence first
        cleaned_sentence = self._clean_description(sentence)
        
        # Define specific description templates based on category and keywords
        description_templates = {
            'structural': {
                'crack': f"Structural crack identified in {location.lower() if location != 'General' else 'building structure'}",
                'column': f"Column integrity issue detected in {location.lower() if location != 'General' else 'structural framework'}",
                'foundation': f"Foundation settlement or damage observed in {location.lower() if location != 'General' else 'building foundation'}",
                'beam': f"Beam deflection or structural concern in {location.lower() if location != 'General' else 'structural system'}",
                'wall': f"Wall structural integrity issue in {location.lower() if location != 'General' else 'building walls'}",
                'settlement': f"Structural settlement damage affecting {location.lower() if location != 'General' else 'building stability'}",
                'slab': f"Concrete slab deterioration or damage in {location.lower() if location != 'General' else 'structural elements'}"
            },
            'electrical': {
                'wiring': f"Electrical wiring safety hazard identified in {location.lower() if location != 'General' else 'electrical system'}",
                'power': f"Power system malfunction or failure in {location.lower() if location != 'General' else 'electrical infrastructure'}",
                'electrical panel': f"Electrical panel requires inspection and maintenance in {location.lower() if location != 'General' else 'electrical room'}",
                'lighting': f"Lighting system defect affecting safety in {location.lower() if location != 'General' else 'illuminated areas'}",
                'outlet': f"Electrical outlet safety concern in {location.lower() if location != 'General' else 'electrical connections'}",
                'circuit': f"Electrical circuit overload or malfunction in {location.lower() if location != 'General' else 'electrical system'}"
            },
            'moisture': {
                'leak': f"Water leakage issue requiring immediate attention in {location.lower() if location != 'General' else 'affected area'}",
                'water ingress': f"Water ingress compromising structural integrity in {location.lower() if location != 'General' else 'building envelope'}",
                'damp': f"Rising damp affecting building materials in {location.lower() if location != 'General' else 'affected zones'}",
                'moisture': f"Moisture infiltration threatening building integrity in {location.lower() if location != 'General' else 'vulnerable areas'}",
                'water': f"Water damage or infiltration issue in {location.lower() if location != 'General' else 'building structure'}",
                'stain': f"Water staining indicating active or past moisture problems in {location.lower() if location != 'General' else 'affected surfaces'}"
            },
            'plumbing': {
                'drain': f"Drainage system blockage or malfunction in {location.lower() if location != 'General' else 'plumbing system'}",
                'pipe': f"Plumbing pipe deterioration or damage in {location.lower() if location != 'General' else 'piping system'}",
                'clog': f"Plumbing blockage requiring professional clearing in {location.lower() if location != 'General' else 'drainage system'}",
                'leak': f"Plumbing leak causing water damage in {location.lower() if location != 'General' else 'plumbing infrastructure'}",
                'tap': f"Plumbing fixture malfunction or damage in {location.lower() if location != 'General' else 'water supply system'}"
            },
            'hvac': {
                'ventilation': f"HVAC ventilation system deficiency in {location.lower() if location != 'General' else 'climate control system'}",
                'heating': f"Heating system malfunction affecting comfort in {location.lower() if location != 'General' else 'HVAC infrastructure'}",
                'cooling': f"Cooling system failure or inefficiency in {location.lower() if location != 'General' else 'air conditioning system'}",
                'air': f"Air quality or circulation issue in {location.lower() if location != 'General' else 'ventilation system'}"
            },
            'safety': {
                'fire': f"Fire safety system deficiency requiring immediate attention in {location.lower() if location != 'General' else 'fire protection system'}",
                'emergency': f"Emergency safety system malfunction in {location.lower() if location != 'General' else 'emergency response system'}",
                'exit': f"Emergency exit access or signage issue in {location.lower() if location != 'General' else 'egress pathways'}",
                'alarm': f"Safety alarm system malfunction in {location.lower() if location != 'General' else 'alarm infrastructure'}"
            }
        }
        
        # Try to find a specific template based on the keyword
        if category in description_templates:
            category_templates = description_templates[category]
            
            # Look for exact keyword matches first
            if keyword.lower() in category_templates:
                base_description = category_templates[keyword.lower()]
            else:
                # Look for partial matches in compound keywords
                matched_template = None
                for template_key, template_desc in category_templates.items():
                    if template_key in keyword.lower() or keyword.lower() in template_key:
                        matched_template = template_desc
                        break
                
                if matched_template:
                    base_description = matched_template
                else:
                    # Fallback to generic category description
                    base_description = f"{category.title()} defect requiring professional assessment in {location.lower() if location != 'General' else 'building system'}"
        else:
            # Fallback for unknown categories
            base_description = f"Building defect requiring professional inspection in {location.lower() if location != 'General' else 'building system'}"
        
        # Add severity context
        if severity == 'critical':
            severity_prefix = "CRITICAL: "
        elif severity == 'high':
            severity_prefix = "HIGH PRIORITY: "
        elif severity == 'urgent':
            severity_prefix = "URGENT: "
        else:
            severity_prefix = ""
        
        # Combine and finalize description
        final_description = severity_prefix + base_description
        
        # If the generated description is too generic, use the cleaned original sentence
        if len(final_description.split()) < 5 and len(cleaned_sentence) > len(final_description):
            final_description = severity_prefix + cleaned_sentence
        
        # Ensure proper formatting
        if not final_description.endswith('.'):
            final_description += '.'
        
        return final_description[:250]  # Limit length but allow more detail
    
    def _clean_description(self, text: str) -> str:
        """Clean and format defect description."""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Ensure proper sentence ending
        if text and text[-1] not in '.!?':
            text += '.'
        
        # Capitalize first letter
        if text:
            text = text[0].upper() + text[1:]
        
        return text[:200]  # Limit description length
    
    def _update_detection_stats(self, defects: List[Dict[str, Any]], processing_time: float):
        """Update detection statistics for monitoring."""
        self.detection_stats['total_analyses'] += 1
        self.detection_stats['total_defects'] += len(defects)
        self.detection_stats['total_processing_time'] += processing_time
        
        if defects:
            avg_confidence = sum(d['confidence'] for d in defects) / len(defects)
            self.confidence_history.append(avg_confidence)
            
            # Keep only last 100 analyses for moving average
            if len(self.confidence_history) > 100:
                self.confidence_history = self.confidence_history[-100:]
    
    def get_detection_statistics(self) -> Dict[str, Any]:
        """Get current detection statistics."""
        stats = dict(self.detection_stats)
        
        if stats.get('total_analyses', 0) > 0:
            stats['avg_defects_per_analysis'] = stats['total_defects'] / stats['total_analyses']
            stats['avg_processing_time'] = stats['total_processing_time'] / stats['total_analyses']
        
        if self.confidence_history:
            stats['avg_confidence'] = sum(self.confidence_history) / len(self.confidence_history)
            stats['confidence_trend'] = 'improving' if len(self.confidence_history) > 10 and \
                sum(self.confidence_history[-10:]) > sum(self.confidence_history[-20:-10]) else 'stable'
        
        return stats
    
    def calibrate_confidence(self, feedback_data: List[Dict[str, Any]]):
        """Calibrate confidence scoring based on feedback."""
        # Implement confidence calibration based on user feedback
        # This would be used to improve accuracy over time
        logger.info(f"Calibrating confidence with {len(feedback_data)} feedback entries")
        # Implementation would update confidence_calibration factors
        pass

def create_enhanced_detector() -> EnhancedDefectDetector:
    """Factory function to create enhanced detector instance."""
    return EnhancedDefectDetector()
