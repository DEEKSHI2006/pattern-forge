"""
Pattern Validation Module
Validates user input patterns and provides helpful suggestions.
"""

from typing import Tuple, List, Dict
import re


def validate_pattern(lines: List[str]) -> Tuple[bool, str]:
    """
    Validate the input pattern for common issues.
    
    Args:
        lines: List of pattern lines
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check for empty input
    if not lines or len(lines) < 1:
        return False, "Pattern is empty. Please enter at least one row."
    
    # Filter out completely empty lines but keep track
    non_empty_lines = [l for l in lines if l.strip()]
    
    if not non_empty_lines:
        return False, "Pattern contains only empty lines."
    
    lengths = [len(line.strip()) for line in non_empty_lines]
    
    # Check for empty rows in the middle
    for i, line in enumerate(lines):
        if not line.strip() and i < len(lines) - 1:
            # Check if there are non-empty lines after this
            if any(l.strip() for l in lines[i+1:]):
                return False, f"Empty row detected at line {i+1}. Patterns should not have gaps."
    
    # Check for consistent characters
    all_chars = set()
    for line in non_empty_lines:
        for char in line:
            if not char.isspace():
                all_chars.add(char)
    
    # Too many different characters might indicate an error
    if len(all_chars) > 10:
        return False, "Too many different characters detected. Use consistent symbols."
    
    # Check for reasonable size
    if len(non_empty_lines) > 50:
        return False, "Pattern is too large. Maximum 50 rows supported."
    
    max_width = max(lengths) if lengths else 0
    if max_width > 100:
        return False, "Pattern is too wide. Maximum width of 100 characters supported."
    
    return True, ""


def analyze_pattern_quality(pattern: str) -> Dict:
    """
    Analyze the pattern and return quality metrics and suggestions.
    
    Returns:
        Dictionary with quality score, issues, and suggestions
    """
    lines = [line.rstrip() for line in pattern.split('\n')]
    non_empty = [l for l in lines if l.strip()]
    
    result = {
        "quality_score": 100,
        "issues": [],
        "suggestions": [],
        "metrics": {
            "rows": len(non_empty),
            "max_width": max(len(l) for l in non_empty) if non_empty else 0,
            "unique_chars": len(set(''.join(non_empty).replace(' ', ''))),
            "symmetry": "unknown"
        }
    }
    
    # Check for trailing spaces
    has_trailing = any(line.rstrip() != line for line in lines if line)
    if has_trailing:
        result["issues"].append("Some lines have trailing spaces")
        result["suggestions"].append("Remove trailing spaces for cleaner pattern detection")
        result["quality_score"] -= 5
    
    # Check for mixed indentation
    indents = [len(line) - len(line.lstrip()) for line in non_empty]
    if indents and max(indents) - min(indents) > 0:
        # Check if indentation follows a pattern
        increasing = all(indents[i] >= indents[i-1] for i in range(1, len(indents)))
        decreasing = all(indents[i] <= indents[i-1] for i in range(1, len(indents)))
        
        if not (increasing or decreasing):
            result["issues"].append("Inconsistent indentation detected")
            result["suggestions"].append("Ensure leading spaces follow a consistent pattern")
            result["quality_score"] -= 10
    
    # Check for symmetry
    if non_empty:
        is_horizontal_symmetric = all(
            line.strip() == line.strip()[::-1] for line in non_empty
        )
        is_vertical_symmetric = non_empty == non_empty[::-1]
        
        if is_horizontal_symmetric and is_vertical_symmetric:
            result["metrics"]["symmetry"] = "both"
        elif is_horizontal_symmetric:
            result["metrics"]["symmetry"] = "horizontal"
        elif is_vertical_symmetric:
            result["metrics"]["symmetry"] = "vertical"
        else:
            result["metrics"]["symmetry"] = "none"
    
    # Check for very small patterns
    if len(non_empty) < 3:
        result["suggestions"].append("Consider using at least 3-5 rows for clearer pattern demonstration")
        result["quality_score"] -= 5
    
    # Check for consistent symbol usage
    chars = set(''.join(non_empty).replace(' ', ''))
    if len(chars) > 3:
        result["issues"].append(f"Multiple symbols detected: {chars}")
        result["suggestions"].append("Stick to one or two symbols for clearer patterns")
        result["quality_score"] -= 15
    
    return result


def suggest_corrections(pattern: str) -> List[str]:
    """
    Suggest possible corrections for the input pattern.
    
    Returns:
        List of suggested corrected patterns
    """
    lines = [line.rstrip() for line in pattern.split('\n') if line.strip()]
    suggestions = []
    
    if not lines:
        return ["Try entering a simple pattern like:\n*\n**\n***"]
    
    # If pattern looks incomplete, suggest completion
    counts = [len(line.strip()) for line in lines]
    
    # Detect increasing pattern and suggest completion
    if counts == list(range(1, len(counts) + 1)):
        # Already valid increasing pattern
        pass
    elif len(counts) >= 2:
        # Check if it starts like an increasing pattern
        if counts[0] == 1 and counts[1] == 2:
            symbol = lines[0].strip()[0]
            completed = '\n'.join(symbol * i for i in range(1, len(counts) + 2))
            suggestions.append(f"Complete the pattern:\n{completed}")
    
    # Suggest common patterns based on first line
    if lines:
        symbol = lines[0].strip()[0] if lines[0].strip() else '*'
        n = len(lines)
        
        if counts != list(range(1, n + 1)):
            suggestions.append(f"Try increasing triangle:\n" + '\n'.join(symbol * i for i in range(1, n + 1)))
        
        if counts != list(range(n, 0, -1)):
            suggestions.append(f"Try decreasing triangle:\n" + '\n'.join(symbol * i for i in range(n, 0, -1)))
    
    return suggestions


def get_example_patterns() -> Dict[str, str]:
    """Return example patterns for each supported type."""
    return {
        "INCREASING": "*\n**\n***\n****\n*****",
        "DECREASING": "*****\n****\n***\n**\n*",
        "PYRAMID": "    *\n   ***\n  *****\n *******\n*********",
        "DIAMOND": "  *\n ***\n*****\n ***\n  *",
        "HOLLOW_PYRAMID": "    *\n   * *\n  *   *\n *     *\n*********",
        "RECTANGLE": "****\n****\n****\n****",
        "HOLLOW_RECTANGLE": "****\n*  *\n*  *\n****",
        "NUMBER_INC": "1\n12\n123\n1234\n12345",
        "FLOYD_TRIANGLE": "1\n2 3\n4 5 6\n7 8 9 10",
        "PASCAL_TRIANGLE": "    1\n   1 1\n  1 2 1\n 1 3 3 1\n1 4 6 4 1",
        "BUTTERFLY": "*    *\n**  **\n******\n**  **\n*    *",
        "SANDGLASS": "*****\n ***\n  *\n ***\n*****",
        "ARROW_RIGHT": "*\n**\n***\n**\n*",
        "PLUS": "  *\n  *\n*****\n  *\n  *"
    }
