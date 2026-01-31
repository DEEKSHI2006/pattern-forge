"""
Advanced Pattern Detection Module
Detects various DSA patterns using mathematical analysis and heuristics.
Supports 20+ pattern types including hollow, number, and alphabet patterns.
"""

from typing import Tuple, Optional, List, Dict


class PatternAnalyzer:
    """Analyzes ASCII patterns and determines their type with detailed metrics."""
    
    def __init__(self, pattern: str):
        self.raw_pattern = pattern
        self.lines = [line.rstrip() for line in pattern.split("\n") if line.strip()]
        self.n = len(self.lines)
        self.counts = [len(line.strip()) for line in self.lines] if self.lines else []
        self.spaces = [len(line) - len(line.lstrip()) for line in self.lines] if self.lines else []
        self.symbol = self._detect_symbol()
        
    def _detect_symbol(self) -> str:
        """Detect the primary symbol used in the pattern."""
        if not self.lines:
            return "*"
        first_char = self.lines[0].strip()[0] if self.lines[0].strip() else "*"
        return first_char
    
    def _is_number_pattern(self) -> bool:
        """Check if pattern uses numbers."""
        return all(
            all(c.isdigit() or c.isspace() for c in line) 
            for line in self.lines
        )
    
    def _is_alphabet_pattern(self) -> bool:
        """Check if pattern uses alphabets in sequence."""
        chars = []
        for line in self.lines:
            for c in line:
                if c.isalpha():
                    chars.append(c.upper())
        if not chars:
            return False
        return chars == [chr(ord('A') + i) for i in range(len(chars))]
    
    def _check_hollow(self) -> bool:
        """Check if pattern is hollow (border only)."""
        if self.n < 3:
            return False
        
        # Check middle rows for hollow interior
        has_hollow_interior = False
        for i, line in enumerate(self.lines):
            stripped = line.strip()
            if i == 0 or i == self.n - 1:
                continue
            # Middle rows need to have actual interior spaces to be hollow
            if len(stripped) > 2:
                middle = stripped[1:-1]
                # Must have spaces in the middle (actual hollow part)
                if ' ' in middle and not middle.replace(' ', ''):
                    has_hollow_interior = True
                elif middle.replace(' ', ''):
                    # Has non-space chars in middle - not hollow
                    return False
        
        return has_hollow_interior


def detect_pattern(pattern: str) -> Tuple[str, int, Optional[str]]:
    """
    Detect the type of pattern from ASCII art input.
    
    Args:
        pattern: Multi-line string containing the ASCII pattern
        
    Returns:
        Tuple of (pattern_type, rows, symbol)
    """
    analyzer = PatternAnalyzer(pattern)
    lines = analyzer.lines
    counts = analyzer.counts
    spaces = analyzer.spaces
    n = analyzer.n
    symbol = analyzer.symbol
    
    if n == 0:
        return "INVALID", 0, None
    
    # Number patterns
    if analyzer._is_number_pattern():
        # Floyd's Triangle: 1, 2 3, 4 5 6, ...
        flat_nums = ''.join(lines).replace(' ', '')
        expected_floyd = ''.join(str(i) for i in range(1, len(flat_nums) + 1))
        if flat_nums == expected_floyd[:len(flat_nums)]:
            return "FLOYD_TRIANGLE", n, None
        
        # Number increment per row: 1, 12, 123
        if all(lines[i].strip() == ''.join(str(j+1) for j in range(i+1)) for i in range(n)):
            return "NUMBER_INC", n, None
        
        # Number decrement: 123, 12, 1
        if all(lines[i].strip() == ''.join(str(j+1) for j in range(n-i)) for i in range(n)):
            return "NUMBER_DEC", n, None
        
        # Same digit repeated per row: 1, 22, 333
        if all(lines[i].strip() == str(i+1) * (i+1) for i in range(n)):
            return "NUMBER_REPEAT", n, None
        
        # Pascal's Triangle detection
        pascal_rows = [[1]]
        for i in range(1, n):
            row = [1]
            for j in range(1, i):
                row.append(pascal_rows[i-1][j-1] + pascal_rows[i-1][j])
            row.append(1)
            pascal_rows.append(row)
        
        expected_pascal = [' '.join(map(str, row)) for row in pascal_rows]
        if all(lines[i].strip() == expected_pascal[i] for i in range(n)):
            return "PASCAL_TRIANGLE", n, None
        
        return "NUMBER_PATTERN", n, None
    
    # Alphabet patterns
    if analyzer._is_alphabet_pattern():
        return "ALPHABET_INC", n, None
    
    # Diamond pattern (combines pyramid and inverted pyramid)
    if n % 2 == 1 and n >= 3:
        mid = n // 2
        upper_counts = counts[:mid + 1]
        lower_counts = counts[mid + 1:]
        
        if (upper_counts == [2*i - 1 for i in range(1, mid + 2)] and 
            lower_counts == [2*i - 1 for i in range(mid, 0, -1)]):
            if analyzer._check_hollow():
                return "HOLLOW_DIAMOND", n, symbol
            return "DIAMOND", n, symbol
    
    # Sandglass (inverted pyramid + pyramid)
    if n % 2 == 1 and n >= 3:
        mid = n // 2
        upper = counts[:mid + 1]
        lower = counts[mid:]
        if (upper == [2*i - 1 for i in range(mid + 1, 0, -1)] and
            lower == [2*i - 1 for i in range(1, mid + 2)]):
            return "SANDGLASS", n, symbol
    
    # Pyramid (centered triangle)
    if counts == [2*i - 1 for i in range(1, n + 1)]:
        if analyzer._check_hollow():
            return "HOLLOW_PYRAMID", n, symbol
        return "PYRAMID", n, symbol
    
    # Inverted Pyramid
    if counts == [2*i - 1 for i in range(n, 0, -1)]:
        if analyzer._check_hollow():
            return "HOLLOW_INV_PYRAMID", n, symbol
        return "INV_PYRAMID", n, symbol
    
    # Right-aligned triangle (increasing)
    if counts == list(range(1, n + 1)):
        if spaces == list(range(n - 1, -1, -1)):
            return "RIGHT_TRIANGLE", n, symbol
        if analyzer._check_hollow():
            return "HOLLOW_TRIANGLE", n, symbol
        return "INCREASING", n, symbol
    
    # Decreasing triangle
    if counts == list(range(n, 0, -1)):
        if spaces == list(range(n)):
            return "RIGHT_INV_TRIANGLE", n, symbol
        return "DECREASING", n, symbol
    
    # Vertical line
    if all(c == 1 for c in counts):
        return "VERTICAL", n, symbol
    
    # Block/Rectangle
    if len(set(counts)) == 1:
        width = counts[0]
        if analyzer._check_hollow():
            return "HOLLOW_RECTANGLE", n, symbol
        if width == n:
            return "SQUARE", n, symbol
        return "RECTANGLE", n, symbol
    
    # Arrow pattern (right arrow)
    if n % 2 == 1:
        mid = n // 2
        if (counts[:mid + 1] == list(range(1, mid + 2)) and
            counts[mid:] == list(range(mid + 1, 0, -1))):
            return "ARROW_RIGHT", n, symbol
    
    # Butterfly pattern
    if n % 2 == 0:
        half = n // 2
        upper = counts[:half]
        lower = counts[half:]
        if upper == list(range(1, half + 1)) and lower == list(range(half, 0, -1)):
            return "BUTTERFLY", n, symbol
    
    # Plus/Cross pattern
    if n % 2 == 1:
        mid_row = n // 2
        if (all(counts[i] == 1 for i in range(n) if i != mid_row) and
            counts[mid_row] == n):
            return "PLUS", n, symbol
    
    # Zigzag pattern
    if len(set(counts)) == 1 and len(set(spaces)) > 1:
        if spaces == list(range(n)) or spaces == list(range(n-1, -1, -1)):
            return "ZIGZAG", n, symbol
    
    return "CUSTOM", n, symbol


def get_pattern_info(pattern_type: str) -> Dict:
    """Get detailed information about a pattern type including difficulty and concepts."""
    info = {
        "INCREASING": {
            "name": "Right Triangle (Increasing)",
            "difficulty": "Easy",
            "concepts": ["Nested Loops", "Row-Column Relationship"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "DECREASING": {
            "name": "Inverted Right Triangle",
            "difficulty": "Easy",
            "concepts": ["Nested Loops", "Reverse Iteration"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "PYRAMID": {
            "name": "Centered Pyramid",
            "difficulty": "Medium",
            "concepts": ["Nested Loops", "Space Management", "Odd Number Series"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "INV_PYRAMID": {
            "name": "Inverted Pyramid",
            "difficulty": "Medium",
            "concepts": ["Nested Loops", "Reverse Odd Series"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "DIAMOND": {
            "name": "Diamond",
            "difficulty": "Medium",
            "concepts": ["Pattern Combination", "Symmetry", "Mid-point Logic"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "HOLLOW_PYRAMID": {
            "name": "Hollow Pyramid",
            "difficulty": "Medium",
            "concepts": ["Conditional Printing", "Border Detection"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "HOLLOW_DIAMOND": {
            "name": "Hollow Diamond",
            "difficulty": "Hard",
            "concepts": ["Complex Conditionals", "Symmetry", "Edge Cases"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "HOLLOW_RECTANGLE": {
            "name": "Hollow Rectangle",
            "difficulty": "Easy",
            "concepts": ["Border Detection", "Conditional Logic"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "PASCAL_TRIANGLE": {
            "name": "Pascal's Triangle",
            "difficulty": "Medium",
            "concepts": ["Combinatorics", "Dynamic Programming", "Binomial Coefficients"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(n)"
        },
        "FLOYD_TRIANGLE": {
            "name": "Floyd's Triangle",
            "difficulty": "Easy",
            "concepts": ["Sequential Numbers", "Counter Variable"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "BUTTERFLY": {
            "name": "Butterfly Pattern",
            "difficulty": "Hard",
            "concepts": ["Mirror Patterns", "Complex Loops", "Symmetry"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "SANDGLASS": {
            "name": "Sandglass/Hourglass",
            "difficulty": "Medium",
            "concepts": ["Inverted Patterns", "Pattern Combination"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "SQUARE": {
            "name": "Square",
            "difficulty": "Easy",
            "concepts": ["Basic Loops", "Fixed Dimensions"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "RECTANGLE": {
            "name": "Rectangle",
            "difficulty": "Easy",
            "concepts": ["Basic Loops", "Different Dimensions"],
            "time_complexity": "O(n×m)",
            "space_complexity": "O(1)"
        },
        "VERTICAL": {
            "name": "Vertical Line",
            "difficulty": "Easy",
            "concepts": ["Single Loop"],
            "time_complexity": "O(n)",
            "space_complexity": "O(1)"
        },
        "RIGHT_TRIANGLE": {
            "name": "Right-Aligned Triangle",
            "difficulty": "Medium",
            "concepts": ["Space Calculation", "Alignment"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "ARROW_RIGHT": {
            "name": "Right Arrow",
            "difficulty": "Medium",
            "concepts": ["Mid-point Logic", "Increasing then Decreasing"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "PLUS": {
            "name": "Plus/Cross",
            "difficulty": "Medium",
            "concepts": ["Center Detection", "Conditional Printing"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "NUMBER_INC": {
            "name": "Number Triangle (Increasing)",
            "difficulty": "Easy",
            "concepts": ["Number Sequences", "Nested Loops"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "NUMBER_DEC": {
            "name": "Number Triangle (Decreasing)",
            "difficulty": "Easy",
            "concepts": ["Reverse Number Sequences"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "NUMBER_REPEAT": {
            "name": "Repeated Numbers Triangle",
            "difficulty": "Easy",
            "concepts": ["Character Repetition", "Row Index Usage"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        },
        "ALPHABET_INC": {
            "name": "Alphabet Triangle",
            "difficulty": "Easy",
            "concepts": ["ASCII Values", "Character Conversion"],
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)"
        }
    }
    return info.get(pattern_type, {
        "name": pattern_type.replace("_", " ").title(),
        "difficulty": "Unknown",
        "concepts": [],
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)"
    })


def get_supported_patterns() -> List[str]:
    """Return list of all supported pattern types."""
    return [
        "INCREASING", "DECREASING", "VERTICAL", "RECTANGLE", "SQUARE",
        "PYRAMID", "INV_PYRAMID", "DIAMOND", "SANDGLASS",
        "HOLLOW_PYRAMID", "HOLLOW_DIAMOND", "HOLLOW_RECTANGLE", "HOLLOW_TRIANGLE",
        "RIGHT_TRIANGLE", "RIGHT_INV_TRIANGLE",
        "NUMBER_INC", "NUMBER_DEC", "NUMBER_REPEAT",
        "FLOYD_TRIANGLE", "PASCAL_TRIANGLE",
        "ALPHABET_INC", "BUTTERFLY", "ARROW_RIGHT", "PLUS", "ZIGZAG"
    ]
