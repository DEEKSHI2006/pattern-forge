"""
Multi-Language Code Template Generator
gitGenerates simple, beginner-friendly code for pattern printing.
"""

from typing import Optional


def python_code(ptype: str, n: int, sym: Optional[str]) -> str:
    """Generate simple Python code for the given pattern type."""
    sym = sym or "*"
    
    templates = {
        "INCREASING": f'''# Right Triangle Pattern
n = {n}
for i in range(1, n + 1):
    print("{sym}" * i)''',
        
        "DECREASING": f'''# Inverted Triangle Pattern
n = {n}
for i in range(n, 0, -1):
    print("{sym}" * i)''',
        
        "VERTICAL": f'''# Vertical Line Pattern
n = {n}
for i in range(n):
    print("{sym}")''',
        
        "RECTANGLE": f'''# Rectangle Pattern
rows = {n}
cols = {n}
for i in range(rows):
    print("{sym}" * cols)''',
        
        "SQUARE": f'''# Square Pattern
n = {n}
for i in range(n):
    print("{sym}" * n)''',
        
        "PYRAMID": f'''# Pyramid Pattern
n = {n}
for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)''',
        
        "INV_PYRAMID": f'''# Inverted Pyramid Pattern
n = {n}
for i in range(n, 0, -1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)''',
        
        "DIAMOND": f'''# Diamond Pattern
n = {n} // 2 + 1

# Upper half
for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)

# Lower half
for i in range(n - 1, 0, -1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)''',
        
        "SANDGLASS": f'''# Sandglass Pattern
n = {n} // 2 + 1

# Upper half (inverted)
for i in range(n, 0, -1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)

# Lower half
for i in range(2, n + 1):
    spaces = " " * (n - i)
    stars = "{sym}" * (2 * i - 1)
    print(spaces + stars)''',
        
        "HOLLOW_PYRAMID": f'''# Hollow Pyramid Pattern
n = {n}
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        if j == 0 or j == 2 * i - 2 or i == n:
            print("{sym}", end="")
        else:
            print(" ", end="")
    print()''',
        
        "HOLLOW_RECTANGLE": f'''# Hollow Rectangle Pattern
n = {n}
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("{sym}", end="")
        else:
            print(" ", end="")
    print()''',
        
        "RIGHT_TRIANGLE": f'''# Right-Aligned Triangle Pattern
n = {n}
for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "{sym}" * i
    print(spaces + stars)''',
        
        "NUMBER_INC": f'''# Number Triangle Pattern
n = {n}
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()''',
        
        "NUMBER_DEC": f'''# Inverted Number Triangle
n = {n}
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()''',
        
        "NUMBER_REPEAT": f'''# Repeated Number Pattern
n = {n}
for i in range(1, n + 1):
    print(str(i) * i)''',
        
        "FLOYD_TRIANGLE": f'''# Floyd's Triangle
n = {n}
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num = num + 1
    print()''',
        
        "PASCAL_TRIANGLE": f'''# Pascal's Triangle
n = {n}
for i in range(n):
    val = 1
    spaces = " " * (n - i - 1)
    print(spaces, end="")
    for j in range(i + 1):
        print(val, end=" ")
        val = val * (i - j) // (j + 1)
    print()''',
        
        "ALPHABET_INC": f'''# Alphabet Triangle Pattern
n = {n}
for i in range(1, n + 1):
    for j in range(i):
        letter = chr(65 + j)  # 65 is ASCII for 'A'
        print(letter, end="")
    print()''',
        
        "BUTTERFLY": f'''# Butterfly Pattern
n = {n} // 2

# Upper half
for i in range(1, n + 1):
    left = "{sym}" * i
    middle = " " * (2 * (n - i))
    right = "{sym}" * i
    print(left + middle + right)

# Lower half
for i in range(n, 0, -1):
    left = "{sym}" * i
    middle = " " * (2 * (n - i))
    right = "{sym}" * i
    print(left + middle + right)''',
        
        "ARROW_RIGHT": f'''# Arrow Pattern
n = {n} // 2 + 1

# Upper half
for i in range(1, n + 1):
    print("{sym}" * i)

# Lower half
for i in range(n - 1, 0, -1):
    print("{sym}" * i)''',
        
        "PLUS": f'''# Plus Pattern
n = {n}
mid = n // 2
for i in range(n):
    for j in range(n):
        if i == mid or j == mid:
            print("{sym}", end="")
        else:
            print(" ", end="")
    print()''',
        
        "ZIGZAG": f'''# Diagonal Pattern
n = {n}
for i in range(n):
    spaces = " " * i
    print(spaces + "{sym}")'''
    }
    
    return templates.get(ptype, f'''# Pattern
n = {n}
for i in range(1, n + 1):
    print("{sym}" * i)''')


def java_code(ptype: str, n: int, sym: Optional[str]) -> str:
    """Generate simple Java code for the given pattern type."""
    sym = sym or "*"
    
    templates = {
        "INCREASING": f'''// Right Triangle Pattern
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        for (int i = 1; i <= n; i++) {{
            for (int j = 1; j <= i; j++) {{
                System.out.print("{sym}");
            }}
            System.out.println();
        }}
    }}
}}''',
        
        "DECREASING": f'''// Inverted Triangle Pattern
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        for (int i = n; i >= 1; i--) {{
            for (int j = 1; j <= i; j++) {{
                System.out.print("{sym}");
            }}
            System.out.println();
        }}
    }}
}}''',
        
        "PYRAMID": f'''// Pyramid Pattern
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        for (int i = 1; i <= n; i++) {{
            // Print spaces
            for (int j = 1; j <= n - i; j++) {{
                System.out.print(" ");
            }}
            // Print stars
            for (int j = 1; j <= 2 * i - 1; j++) {{
                System.out.print("{sym}");
            }}
            System.out.println();
        }}
    }}
}}''',
        
        "NUMBER_INC": f'''// Number Triangle Pattern
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        for (int i = 1; i <= n; i++) {{
            for (int j = 1; j <= i; j++) {{
                System.out.print(j);
            }}
            System.out.println();
        }}
    }}
}}''',
        
        "FLOYD_TRIANGLE": f'''// Floyd's Triangle
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        int num = 1;
        for (int i = 1; i <= n; i++) {{
            for (int j = 1; j <= i; j++) {{
                System.out.print(num + " ");
                num++;
            }}
            System.out.println();
        }}
    }}
}}'''
    }
    
    return templates.get(ptype, f'''// Pattern
public class Pattern {{
    public static void main(String[] args) {{
        int n = {n};
        for (int i = 1; i <= n; i++) {{
            for (int j = 1; j <= i; j++) {{
                System.out.print("{sym}");
            }}
            System.out.println();
        }}
    }}
}}''')


def cpp_code(ptype: str, n: int, sym: Optional[str]) -> str:
    """Generate simple C++ code for the given pattern type."""
    sym = sym or "*"
    
    templates = {
        "INCREASING": f'''// Right Triangle Pattern
#include <iostream>
using namespace std;

int main() {{
    int n = {n};
    for (int i = 1; i <= n; i++) {{
        for (int j = 1; j <= i; j++) {{
            cout << "{sym}";
        }}
        cout << endl;
    }}
    return 0;
}}''',
        
        "DECREASING": f'''// Inverted Triangle Pattern
#include <iostream>
using namespace std;

int main() {{
    int n = {n};
    for (int i = n; i >= 1; i--) {{
        for (int j = 1; j <= i; j++) {{
            cout << "{sym}";
        }}
        cout << endl;
    }}
    return 0;
}}''',
        
        "PYRAMID": f'''// Pyramid Pattern
#include <iostream>
using namespace std;

int main() {{
    int n = {n};
    for (int i = 1; i <= n; i++) {{
        // Print spaces
        for (int j = 1; j <= n - i; j++) {{
            cout << " ";
        }}
        // Print stars
        for (int j = 1; j <= 2 * i - 1; j++) {{
            cout << "{sym}";
        }}
        cout << endl;
    }}
    return 0;
}}''',
        
        "NUMBER_INC": f'''// Number Triangle Pattern
#include <iostream>
using namespace std;

int main() {{
    int n = {n};
    for (int i = 1; i <= n; i++) {{
        for (int j = 1; j <= i; j++) {{
            cout << j;
        }}
        cout << endl;
    }}
    return 0;
}}'''
    }
    
    return templates.get(ptype, f'''// Pattern
#include <iostream>
using namespace std;

int main() {{
    int n = {n};
    for (int i = 1; i <= n; i++) {{
        for (int j = 1; j <= i; j++) {{
            cout << "{sym}";
        }}
        cout << endl;
    }}
    return 0;
}}''')


def javascript_code(ptype: str, n: int, sym: Optional[str]) -> str:
    """Generate simple JavaScript code for the given pattern type."""
    sym = sym or "*"
    
    templates = {
        "INCREASING": f'''// Right Triangle Pattern
let n = {n};
for (let i = 1; i <= n; i++) {{
    console.log("{sym}".repeat(i));
}}''',
        
        "DECREASING": f'''// Inverted Triangle Pattern
let n = {n};
for (let i = n; i >= 1; i--) {{
    console.log("{sym}".repeat(i));
}}''',
        
        "PYRAMID": f'''// Pyramid Pattern
let n = {n};
for (let i = 1; i <= n; i++) {{
    let spaces = " ".repeat(n - i);
    let stars = "{sym}".repeat(2 * i - 1);
    console.log(spaces + stars);
}}''',
        
        "NUMBER_INC": f'''// Number Triangle Pattern
let n = {n};
for (let i = 1; i <= n; i++) {{
    let row = "";
    for (let j = 1; j <= i; j++) {{
        row += j;
    }}
    console.log(row);
}}''',
        
        "FLOYD_TRIANGLE": f'''// Floyd's Triangle
let n = {n};
let num = 1;
for (let i = 1; i <= n; i++) {{
    let row = "";
    for (let j = 1; j <= i; j++) {{
        row += num + " ";
        num++;
    }}
    console.log(row);
}}'''
    }
    
    return templates.get(ptype, f'''// Pattern
let n = {n};
for (let i = 1; i <= n; i++) {{
    console.log("{sym}".repeat(i));
}}''')


def generate_code(ptype: str, n: int, sym: Optional[str], lang: str) -> str:
    """
    Generate code for the specified pattern in the requested language.
    
    Args:
        ptype: Pattern type identifier
        n: Number of rows/size
        sym: Symbol to use (default: *)
        lang: Target programming language
        
    Returns:
        Generated code as string
    """
    generators = {
        "python": python_code,
        "java": java_code,
        "cpp": cpp_code,
        "c++": cpp_code,
        "javascript": javascript_code,
        "js": javascript_code
    }
    
    generator = generators.get(lang.lower())
    if generator:
        return generator(ptype, n, sym)
    
    return f"// Language '{lang}' is not supported.\n// Available: Python, Java, C++, JavaScript"


def get_supported_languages() -> list:
    """Return list of supported programming languages."""
    return ["python", "java", "cpp", "javascript"]
