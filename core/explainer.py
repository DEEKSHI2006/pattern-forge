"""
Pattern Explanation Module
Provides detailed step-by-step explanations and complexity analysis for DSA patterns.
"""

from typing import Dict, List
from core.pattern_detector import get_pattern_info


def explain(ptype: str) -> str:
    """Generate a concise explanation of the pattern logic."""
    explanations = {
        "INCREASING": "Outer loop controls rows (1 to n). Inner loop prints symbols equal to the current row number.",
        "DECREASING": "Outer loop runs from n to 1. Inner loop prints symbols equal to the current row number, decreasing each iteration.",
        "VERTICAL": "Single loop iterates n times, printing one symbol per line.",
        "RECTANGLE": "Two nested loops: outer for rows, inner for columns. Each cell prints the same symbol.",
        "SQUARE": "Special case of rectangle where rows equal columns (n × n grid).",
        "PYRAMID": "Uses leading spaces (n-i) for centering and prints odd numbers of symbols (2i-1) per row.",
        "INV_PYRAMID": "Inverted pyramid starts with maximum width and decreases. Spaces increase as symbols decrease.",
        "DIAMOND": "Combines pyramid (upper half) and inverted pyramid (lower half). Middle row is the widest.",
        "SANDGLASS": "Opposite of diamond - starts wide, narrows to middle, then expands again.",
        "HOLLOW_PYRAMID": "Only prints symbols at the borders (first position, last position, or bottom row).",
        "HOLLOW_DIAMOND": "Diamond shape with only border symbols. Interior positions print spaces.",
        "HOLLOW_RECTANGLE": "Prints symbols only when on the first/last row or first/last column.",
        "RIGHT_TRIANGLE": "Right-aligned triangle uses leading spaces (n-i) before printing i symbols.",
        "RIGHT_INV_TRIANGLE": "Inverted right-aligned triangle with increasing spaces and decreasing symbols.",
        "NUMBER_INC": "Instead of symbols, prints numbers 1 to i on each row i. Demonstrates nested counting.",
        "NUMBER_DEC": "Prints decreasing number sequences. Row i has numbers 1 to (n-i+1).",
        "NUMBER_REPEAT": "Each row i prints the digit i repeated i times (e.g., row 3 prints '333').",
        "FLOYD_TRIANGLE": "Sequential numbers across all rows. Uses a counter variable that increments with each print.",
        "PASCAL_TRIANGLE": "Each number is the sum of the two numbers above it. Uses combinatorics formula: C(n,r) = n!/(r!(n-r)!).",
        "ALPHABET_INC": "Similar to number patterns but uses ASCII values. chr(65) = 'A', increments for subsequent letters.",
        "BUTTERFLY": "Two mirrored triangles with a gap between them. Upper and lower halves are mirror images.",
        "ARROW_RIGHT": "Combines increasing triangle (1 to mid) with decreasing (mid to 1). Creates arrow pointing right.",
        "PLUS": "Prints symbols only when row equals middle or column equals middle, creating a + shape.",
        "ZIGZAG": "Diagonal pattern achieved by varying the number of leading spaces per row."
    }
    return explanations.get(ptype, "Pattern detected. Analyze the row-column relationship to understand the logic.")


def get_detailed_explanation(ptype: str) -> Dict:
    """
    Get comprehensive explanation including step-by-step breakdown and complexity.
    
    Returns:
        Dictionary with explanation, steps, complexity, and tips.
    """
    info = get_pattern_info(ptype)
    
    detailed = {
        "INCREASING": {
            "summary": "Right triangle pattern where each row has symbols equal to its row number.",
            "steps": [
                "Initialize outer loop from i = 1 to n (number of rows)",
                "For each row i, initialize inner loop from j = 1 to i",
                "Print the symbol in inner loop without newline",
                "After inner loop completes, print newline to move to next row"
            ],
            "key_insight": "The inner loop count equals the outer loop variable (j ≤ i)",
            "common_mistakes": [
                "Off-by-one errors in loop bounds",
                "Forgetting to print newline after each row"
            ],
            "variations": [
                "Use different symbols or numbers",
                "Right-align by adding leading spaces"
            ]
        },
        "PYRAMID": {
            "summary": "Centered triangle where each row has an odd number of symbols (1, 3, 5, ...).",
            "steps": [
                "Outer loop: i from 1 to n",
                "Print (n - i) leading spaces for centering",
                "Print (2*i - 1) symbols for the pyramid width",
                "Move to next line"
            ],
            "key_insight": "Spaces decrease (n-i) while symbols increase in odd sequence (2i-1)",
            "common_mistakes": [
                "Wrong formula for spaces or symbols",
                "Not accounting for the odd number sequence"
            ],
            "variations": [
                "Inverted pyramid (reverse the formulas)",
                "Hollow pyramid (print only edges)"
            ]
        },
        "DIAMOND": {
            "summary": "Two pyramids joined at their bases - one upright, one inverted.",
            "steps": [
                "Calculate middle point: mid = n / 2 + 1",
                "Upper half: pyramid pattern from 1 to mid rows",
                "Lower half: inverted pyramid from mid-1 to 1",
                "Each half uses its own space and symbol calculations"
            ],
            "key_insight": "Diamond is a composition of two simpler patterns",
            "common_mistakes": [
                "Duplicating or skipping the middle row",
                "Inconsistent centering between halves"
            ],
            "variations": [
                "Hollow diamond (only borders)",
                "Numbered diamond"
            ]
        },
        "PASCAL_TRIANGLE": {
            "summary": "Mathematical triangle where each number is the sum of two numbers above it.",
            "steps": [
                "Each row i has (i+1) elements",
                "First and last elements of each row are 1",
                "Middle elements: value[j] = prevRow[j-1] + prevRow[j]",
                "Alternative: Use formula C(n,r) = n! / (r! × (n-r)!)"
            ],
            "key_insight": "Uses dynamic programming or combinatorics",
            "common_mistakes": [
                "Integer overflow for large n",
                "Index out of bounds when accessing previous row"
            ],
            "variations": [
                "Store only current and previous rows for O(n) space",
                "Use iterative formula: val = val * (i-j) / (j+1)"
            ]
        },
        "FLOYD_TRIANGLE": {
            "summary": "Triangle where consecutive numbers fill positions left to right, top to bottom.",
            "steps": [
                "Initialize counter num = 1",
                "Outer loop: i from 1 to n (rows)",
                "Inner loop: j from 1 to i (columns in current row)",
                "Print num and increment: print(num++)"
            ],
            "key_insight": "Single counter variable tracks the next number to print",
            "common_mistakes": [
                "Resetting counter for each row",
                "Spacing issues between numbers"
            ],
            "variations": [
                "Reverse order (largest at top)",
                "Even numbers only, odd numbers only"
            ]
        },
        "HOLLOW_PYRAMID": {
            "summary": "Pyramid shape where only the border symbols are printed.",
            "steps": [
                "For each position, check if it's on the border",
                "Border conditions: first column (j==0), last column (j==2i-2), or last row (i==n)",
                "If border: print symbol; else: print space",
                "Maintain the same spacing logic as solid pyramid"
            ],
            "key_insight": "Use conditional logic to distinguish border from interior",
            "common_mistakes": [
                "Missing the bottom row condition",
                "Incorrect edge detection formula"
            ],
            "variations": [
                "Hollow diamond, hollow rectangle",
                "Different border symbols"
            ]
        },
        "BUTTERFLY": {
            "summary": "Two back-to-back triangles creating a butterfly wing shape.",
            "steps": [
                "Calculate half = n / 2",
                "Upper half: print i stars, then 2*(half-i) spaces, then i stars",
                "Lower half: mirror of upper half",
                "Middle row has no gap between the two halves"
            ],
            "key_insight": "Each row prints LEFT_STARS + MIDDLE_SPACES + RIGHT_STARS",
            "common_mistakes": [
                "Wrong middle space calculation",
                "Not handling even/odd n correctly"
            ],
            "variations": [
                "Rotated butterfly",
                "With different symbols for each wing"
            ]
        }
    }
    
    result = detailed.get(ptype, {
        "summary": explain(ptype),
        "steps": ["Analyze the pattern row by row", "Identify the relationship between row number and content", "Implement using nested loops"],
        "key_insight": "Focus on what changes between rows",
        "common_mistakes": ["Loop boundary errors", "Missing edge cases"],
        "variations": ["Try different symbols", "Combine with other patterns"]
    })
    
    # Add complexity info from pattern_info
    result["time_complexity"] = info.get("time_complexity", "O(n²)")
    result["space_complexity"] = info.get("space_complexity", "O(1)")
    result["difficulty"] = info.get("difficulty", "Medium")
    result["concepts"] = info.get("concepts", [])
    
    return result


def get_learning_tips(ptype: str) -> List[str]:
    """Get tips for learning and mastering this pattern type."""
    general_tips = [
        "Start by drawing the pattern on paper and labeling row/column indices",
        "Identify what stays constant vs what changes per row",
        "Break complex patterns into simpler sub-patterns",
        "Test your code with n=1, n=2, and n=5 to catch edge cases"
    ]
    
    specific_tips = {
        "PYRAMID": [
            "Remember: spaces = (n - row), symbols = (2*row - 1)",
            "The total width of each row is constant: (2n - 1)"
        ],
        "DIAMOND": [
            "Code the upper and lower halves separately first",
            "Watch out for the middle row - don't print it twice"
        ],
        "PASCAL_TRIANGLE": [
            "Each element can be computed from the previous: C(n,k) = C(n,k-1) * (n-k+1) / k",
            "This is used in binomial expansion and probability"
        ],
        "HOLLOW_PYRAMID": [
            "Condition: (j == 0 || j == width-1 || i == n)",
            "The interior is filled with spaces, not skipped"
        ]
    }
    
    return specific_tips.get(ptype, []) + general_tips


def format_explanation_html(ptype: str) -> str:
    """Format explanation as HTML for rich display."""
    detailed = get_detailed_explanation(ptype)
    info = get_pattern_info(ptype)
    
    html = f"""
    <div class="explanation-card">
        <h3>{info.get('name', ptype)}</h3>
        <div class="difficulty-badge difficulty-{detailed['difficulty'].lower()}">{detailed['difficulty']}</div>
        
        <p class="summary">{detailed['summary']}</p>
        
        <div class="complexity">
            <span><strong>Time:</strong> {detailed['time_complexity']}</span>
            <span><strong>Space:</strong> {detailed['space_complexity']}</span>
        </div>
        
        <div class="concepts">
            <strong>Concepts:</strong> {', '.join(detailed['concepts']) if detailed['concepts'] else 'Loops, Conditionals'}
        </div>
        
        <div class="steps">
            <h4>Step-by-Step:</h4>
            <ol>
                {''.join(f'<li>{step}</li>' for step in detailed['steps'])}
            </ol>
        </div>
        
        <div class="insight">
            <strong>💡 Key Insight:</strong> {detailed['key_insight']}
        </div>
    </div>
    """
    return html
