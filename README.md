# 🔷 PatternForge - DSA Pattern Code Generator

<div align="center">

![PatternForge Banner](https://img.shields.io/badge/PatternForge-DSA%20Pattern%20Generator-6366f1?style=for-the-badge&logo=python&logoColor=white)

[![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0+-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-50+-success?style=flat-square)](tests/)

**Transform ASCII patterns into production-ready code instantly**

[Live Demo](#) · [Report Bug](../../issues) · [Request Feature](../../issues)

</div>

---

## 📖 About The Project

**PatternForge** is an intelligent web application that analyzes ASCII art patterns and automatically generates the corresponding code to recreate them. Perfect for DSA practice, interview preparation, and learning nested loop concepts.

### ✨ Key Features

- 🎯 **Smart Pattern Recognition** - Detects 20+ pattern types automatically
- 🌐 **Multi-Language Support** - Generate code in Python, Java, C++, and JavaScript
- 📚 **Educational Explanations** - Step-by-step breakdowns with complexity analysis
- 🎨 **Modern UI** - Beautiful, responsive interface with dark mode
- 📋 **One-Click Copy** - Copy generated code instantly
- 🔍 **Pattern Gallery** - Browse and try example patterns
- 🚀 **RESTful API** - Integrate with your own applications

---

## 🎯 Supported Patterns

| Category | Patterns |
|----------|----------|
| **Basic Triangles** | Increasing, Decreasing, Vertical |
| **Centered Shapes** | Pyramid, Inverted Pyramid, Diamond |
| **Hollow Shapes** | Hollow Pyramid, Hollow Diamond, Hollow Rectangle |
| **Number Patterns** | Number Triangle, Floyd's Triangle, Pascal's Triangle |
| **Advanced** | Butterfly, Sandglass, Arrow, Plus/Cross |
| **Alignment** | Right Triangle, Right-Aligned Inverted |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/patternforge.git
   cd patternforge
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   ```
   http://localhost:5000
   ```

---

## 📸 Screenshots

### Main Interface
```
┌─────────────────────────────────────────────────────────────┐
│  🔷 PatternForge                                            │
│  Transform ASCII patterns into code instantly               │
├────────────────────────────┬────────────────────────────────┤
│  📝 Input Pattern          │  💻 Generated Code              │
│  ┌────────────────────┐    │  ┌────────────────────────┐    │
│  │ *                  │    │  │ for i in range(1, 6):  │    │
│  │ **                 │    │  │     print("*" * i)     │    │
│  │ ***                │    │  └────────────────────────┘    │
│  │ ****               │    │                                │
│  │ *****              │    │  📊 Complexity: O(n²)          │
│  └────────────────────┘    │  📚 Difficulty: Easy           │
│                            │                                │
│  [🐍 Python ▾] [Generate]  │  [📋 Copy]                     │
└────────────────────────────┴────────────────────────────────┘
```

---

## 🔌 API Reference

### Generate Code
```http
POST /generate
Content-Type: application/json

{
  "pattern": "*\n**\n***",
  "language": "python"
}
```

**Response:**
```json
{
  "success": true,
  "pattern_type": "INCREASING",
  "pattern_name": "Right Triangle (Increasing)",
  "code": "for i in range(1, 4):\n    print(\"*\" * i)",
  "explanation": "Outer loop controls rows...",
  "complexity": {
    "time": "O(n²)",
    "space": "O(1)"
  },
  "difficulty": "Easy"
}
```

### List All Patterns
```http
GET /api/patterns
```

### Get Example Patterns
```http
GET /api/examples
```

### Health Check
```http
GET /health
```

---

## 🏗️ Project Structure

```
patternforge/
├── app.py                 # Flask application & routes
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── core/                 # Core business logic
│   ├── pattern_detector.py   # Pattern recognition engine
│   ├── code_templates.py     # Multi-language code generation
│   ├── explainer.py          # Educational explanations
│   └── validators.py         # Input validation & quality
│
├── templates/            # HTML templates
│   └── index.html           # Main application page
│
├── static/               # Static assets
│   ├── style.css            # Modern CSS styling
│   └── script.js            # Frontend JavaScript
│
└── tests/                # Test suite
    └── test_patterns.py     # Comprehensive tests
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=core --cov-report=html

# Run specific test class
pytest tests/test_patterns.py::TestPatternDetection -v
```

---

## 🛠️ Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Styling:** Custom CSS with CSS Variables
- **Fonts:** Inter, JetBrains Mono
- **Icons:** Font Awesome 6
- **Testing:** pytest

---

## 📈 What I Learned

Building PatternForge taught me:

- **Algorithm Design** - Pattern recognition using mathematical analysis
- **Clean Architecture** - Separating concerns into modules (detection, generation, explanation)
- **API Design** - RESTful endpoints with proper error handling
- **Frontend Development** - Modern CSS techniques, responsive design
- **Testing** - Comprehensive test suites with pytest
- **Documentation** - Writing clear API docs and README

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions
- Add more pattern types
- Support additional languages (Go, Rust, C#)
- Add pattern visualization/animation
- Implement pattern input via drawing

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 📬 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/yourusername/patternforge](https://github.com/yourusername/patternforge)

---

<div align="center">

**⭐ Star this repo if you found it helpful!**

Made with ❤️ for DSA learners everywhere

</div>
