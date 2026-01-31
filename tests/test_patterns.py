"""
Comprehensive Test Suite for PatternForge
Tests pattern detection, code generation, and validation
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.pattern_detector import detect_pattern, get_pattern_info, get_supported_patterns, PatternAnalyzer
from core.validators import validate_pattern, analyze_pattern_quality, get_example_patterns
from core.code_templates import generate_code, get_supported_languages
from core.explainer import explain, get_detailed_explanation


class TestPatternDetection:
    """Tests for pattern detection module"""
    
    def test_vertical_pattern(self):
        """Test vertical line detection"""
        pattern = "*\n*\n*"
        result = detect_pattern(pattern)
        assert result[0] == "VERTICAL"
        assert result[1] == 3
        assert result[2] == "*"
    
    def test_increasing_pattern(self):
        """Test increasing triangle detection"""
        pattern = "*\n**\n***"
        result = detect_pattern(pattern)
        assert result[0] == "INCREASING"
        assert result[1] == 3
    
    def test_decreasing_pattern(self):
        """Test decreasing triangle detection"""
        pattern = "*****\n****\n***\n**\n*"
        result = detect_pattern(pattern)
        assert result[0] == "DECREASING"
        assert result[1] == 5
    
    def test_pyramid_pattern(self):
        """Test pyramid detection"""
        pattern = "  *\n ***\n*****"
        result = detect_pattern(pattern)
        assert result[0] == "PYRAMID"
        assert result[1] == 3
    
    def test_inverted_pyramid_pattern(self):
        """Test inverted pyramid detection"""
        pattern = "*****\n ***\n  *"
        result = detect_pattern(pattern)
        assert result[0] == "INV_PYRAMID"
        assert result[1] == 3
    
    def test_diamond_pattern(self):
        """Test diamond detection"""
        pattern = "  *\n ***\n*****\n ***\n  *"
        result = detect_pattern(pattern)
        assert result[0] == "DIAMOND"
        assert result[1] == 5
    
    def test_rectangle_pattern(self):
        """Test rectangle detection"""
        pattern = "****\n****\n****"
        result = detect_pattern(pattern)
        assert result[0] == "RECTANGLE"
        assert result[1] == 3
    
    def test_square_pattern(self):
        """Test square detection (n x n)"""
        pattern = "***\n***\n***"
        result = detect_pattern(pattern)
        assert result[0] == "SQUARE"
        assert result[1] == 3
    
    def test_number_increasing_pattern(self):
        """Test number increasing triangle"""
        pattern = "1\n12\n123\n1234"
        result = detect_pattern(pattern)
        assert result[0] == "NUMBER_INC"
        assert result[1] == 4
    
    def test_number_repeat_pattern(self):
        """Test repeated number pattern"""
        pattern = "1\n22\n333\n4444"
        result = detect_pattern(pattern)
        assert result[0] == "NUMBER_REPEAT"
        assert result[1] == 4
    
    def test_floyd_triangle(self):
        """Test Floyd's triangle detection"""
        pattern = "1\n2 3\n4 5 6\n7 8 9 10"
        result = detect_pattern(pattern)
        assert result[0] == "FLOYD_TRIANGLE"
    
    def test_sandglass_pattern(self):
        """Test sandglass/hourglass detection"""
        pattern = "*****\n ***\n  *\n ***\n*****"
        result = detect_pattern(pattern)
        assert result[0] == "SANDGLASS"
    
    def test_arrow_right_pattern(self):
        """Test right arrow pattern"""
        pattern = "*\n**\n***\n**\n*"
        result = detect_pattern(pattern)
        assert result[0] == "ARROW_RIGHT"
    
    def test_empty_pattern(self):
        """Test empty pattern returns INVALID"""
        pattern = ""
        result = detect_pattern(pattern)
        assert result[0] == "INVALID"
    
    def test_custom_symbol(self):
        """Test pattern with custom symbol"""
        pattern = "#\n##\n###"
        result = detect_pattern(pattern)
        assert result[0] == "INCREASING"
        assert result[2] == "#"
    
    def test_pattern_info(self):
        """Test get_pattern_info returns correct data"""
        info = get_pattern_info("PYRAMID")
        assert "name" in info
        assert "difficulty" in info
        assert "concepts" in info
        assert info["difficulty"] == "Medium"
    
    def test_supported_patterns_list(self):
        """Test that supported patterns list is not empty"""
        patterns = get_supported_patterns()
        assert len(patterns) > 15  # Should have at least 15 patterns
        assert "PYRAMID" in patterns
        assert "DIAMOND" in patterns


class TestPatternAnalyzer:
    """Tests for PatternAnalyzer class"""
    
    def test_analyzer_counts(self):
        """Test that analyzer calculates counts correctly"""
        analyzer = PatternAnalyzer("*\n**\n***")
        assert analyzer.counts == [1, 2, 3]
        assert analyzer.n == 3
    
    def test_analyzer_symbol_detection(self):
        """Test symbol detection"""
        analyzer = PatternAnalyzer("@\n@@\n@@@")
        assert analyzer.symbol == "@"
    
    def test_number_pattern_detection(self):
        """Test _is_number_pattern method"""
        analyzer = PatternAnalyzer("123\n456")
        assert analyzer._is_number_pattern() == True
        
        analyzer2 = PatternAnalyzer("***")
        assert analyzer2._is_number_pattern() == False
    
    def test_hollow_detection(self):
        """Test _check_hollow method"""
        hollow = PatternAnalyzer("***\n* *\n***")
        assert hollow._check_hollow() == True
        
        solid = PatternAnalyzer("***\n***\n***")
        assert solid._check_hollow() == False


class TestValidation:
    """Tests for validation module"""
    
    def test_valid_pattern(self):
        """Test valid pattern passes validation"""
        lines = ["*", "**", "***"]
        valid, msg = validate_pattern(lines)
        assert valid == True
        assert msg == ""
    
    def test_empty_pattern_validation(self):
        """Test empty pattern fails validation"""
        valid, msg = validate_pattern([])
        assert valid == False
        assert "empty" in msg.lower()
    
    def test_pattern_quality_analysis(self):
        """Test quality analysis returns expected structure"""
        quality = analyze_pattern_quality("*\n**\n***")
        assert "quality_score" in quality
        assert "issues" in quality
        assert "suggestions" in quality
        assert "metrics" in quality
    
    def test_example_patterns_available(self):
        """Test that example patterns are available"""
        examples = get_example_patterns()
        assert len(examples) > 0
        assert "PYRAMID" in examples
        assert "INCREASING" in examples


class TestCodeGeneration:
    """Tests for code generation module"""
    
    def test_python_code_generation(self):
        """Test Python code generation"""
        code = generate_code("INCREASING", 5, "*", "python")
        assert "for" in code
        assert "range" in code
        assert "print" in code
    
    def test_java_code_generation(self):
        """Test Java code generation"""
        code = generate_code("INCREASING", 5, "*", "java")
        assert "public class" in code
        assert "for" in code
        assert "System.out" in code
    
    def test_cpp_code_generation(self):
        """Test C++ code generation"""
        code = generate_code("INCREASING", 5, "*", "cpp")
        assert "#include" in code
        assert "cout" in code
    
    def test_javascript_code_generation(self):
        """Test JavaScript code generation"""
        code = generate_code("INCREASING", 5, "*", "javascript")
        assert "for" in code
        assert "console.log" in code
    
    def test_pyramid_code_generation(self):
        """Test pyramid code generation has spacing logic"""
        code = generate_code("PYRAMID", 5, "*", "python")
        assert "print" in code
    
    def test_diamond_code_generation(self):
        """Test diamond code has loop structure"""
        code = generate_code("DIAMOND", 5, "*", "python")
        assert "for" in code
    
    def test_floyd_triangle_generation(self):
        """Test Floyd's triangle has counter"""
        code = generate_code("FLOYD_TRIANGLE", 5, None, "python")
        assert "num" in code
    
    def test_supported_languages_list(self):
        """Test supported languages list"""
        languages = get_supported_languages()
        assert "python" in languages
        assert "java" in languages
        assert "cpp" in languages
        assert "javascript" in languages
    
    def test_unsupported_language(self):
        """Test unsupported language returns error message"""
        code = generate_code("INCREASING", 5, "*", "rust")
        assert "not supported" in code.lower()


class TestExplainer:
    """Tests for explanation module"""
    
    def test_basic_explanation(self):
        """Test basic explanation returns string"""
        exp = explain("INCREASING")
        assert isinstance(exp, str)
        assert len(exp) > 10
    
    def test_detailed_explanation(self):
        """Test detailed explanation structure"""
        detailed = get_detailed_explanation("PYRAMID")
        assert "summary" in detailed
        assert "steps" in detailed
        assert "time_complexity" in detailed
        assert "space_complexity" in detailed
    
    def test_explanation_contains_loop_info(self):
        """Test explanations mention loops"""
        exp = explain("INCREASING")
        assert "loop" in exp.lower()
    
    def test_pyramid_explanation_mentions_spaces(self):
        """Test pyramid explanation mentions spacing"""
        exp = explain("PYRAMID")
        assert "space" in exp.lower()


class TestIntegration:
    """Integration tests"""
    
    def test_detect_and_generate(self):
        """Test complete flow: detect pattern and generate code"""
        pattern = "*\n**\n***\n****"
        ptype, n, sym = detect_pattern(pattern)
        
        assert ptype == "INCREASING"
        
        code = generate_code(ptype, n, sym, "python")
        assert "for" in code
        
        explanation = explain(ptype)
        assert len(explanation) > 0
    
    def test_all_examples_detectable(self):
        """Test that all example patterns can be detected"""
        examples = get_example_patterns()
        
        for pattern_type, pattern in examples.items():
            detected, _, _ = detect_pattern(pattern)
            # Some patterns might be detected as variants
            assert detected != "INVALID", f"Failed to detect {pattern_type}"
    
    def test_all_patterns_have_python_code(self):
        """Test all supported patterns have Python code templates"""
        for ptype in get_supported_patterns():
            code = generate_code(ptype, 5, "*", "python")
            # Should not contain "not yet implemented" for main patterns
            if ptype in ["INCREASING", "DECREASING", "PYRAMID", "DIAMOND"]:
                assert "not yet implemented" not in code.lower()


class TestEdgeCases:
    """Edge case tests"""
    
    def test_single_row_pattern(self):
        """Test single row pattern"""
        pattern = "*****"
        result = detect_pattern(pattern)
        assert result[1] == 1
    
    def test_whitespace_handling(self):
        """Test patterns with trailing whitespace"""
        pattern = "*  \n**  \n***  "
        result = detect_pattern(pattern)
        assert result[0] == "INCREASING"
    
    def test_large_pattern(self):
        """Test large pattern (10 rows)"""
        pattern = "\n".join("*" * i for i in range(1, 11))
        result = detect_pattern(pattern)
        assert result[0] == "INCREASING"
        assert result[1] == 10
    
    def test_mixed_symbols_detected(self):
        """Test that mixed symbols are handled"""
        pattern = "#$%\n#$%\n#$%"
        result = detect_pattern(pattern)
        assert result[0] != "INVALID"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
