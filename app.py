"""
DSA Pattern Code Generator API
A Flask-based web application that converts ASCII patterns into code.
Supports multiple languages and provides detailed explanations.
"""

from flask import Flask, render_template, request, jsonify, send_file
from core.pattern_detector import detect_pattern, get_pattern_info, get_supported_patterns
from core.validators import validate_pattern, analyze_pattern_quality, get_example_patterns
from core.code_templates import generate_code, get_supported_languages
from core.explainer import explain, get_detailed_explanation, get_learning_tips
import random
import io
import json

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False


@app.route("/")
def home():
    """Render the main application page."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    """
    Generate code from an ASCII pattern.
    """
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
            
        pattern = data.get("pattern", "")
        lang = data.get("language", "python")
        
        if not pattern or not pattern.strip():
            return jsonify({"error": "Please enter a pattern"}), 400

        lines = pattern.split("\n")
        valid, msg = validate_pattern(lines)
        if not valid:
            return jsonify({"error": msg}), 400

        ptype, n, sym = detect_pattern(pattern)
        if ptype == "INVALID":
            quality = analyze_pattern_quality(pattern)
            error_msg = "Pattern could not be recognized."
            if quality["suggestions"]:
                error_msg += f" Suggestion: {quality['suggestions'][0]}"
            return jsonify({"error": error_msg}), 400

        info = get_pattern_info(ptype)
        detailed = get_detailed_explanation(ptype)
        code = generate_code(ptype, n, sym, lang)
        explanation = explain(ptype)

        return jsonify({
            "success": True,
            "pattern_type": ptype,
            "pattern_name": info.get("name", ptype.replace("_", " ").title()),
            "rows": n,
            "symbol": sym,
            "code": code,
            "explanation": explanation,
            "detailed": {
                "summary": detailed.get("summary", ""),
                "steps": detailed.get("steps", []),
                "key_insight": detailed.get("key_insight", ""),
                "common_mistakes": detailed.get("common_mistakes", [])
            },
            "complexity": {
                "time": detailed.get("time_complexity", "O(n²)"),
                "space": detailed.get("space_complexity", "O(1)")
            },
            "difficulty": info.get("difficulty", "Medium"),
            "concepts": info.get("concepts", [])
        })
        
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500


@app.route("/api/patterns", methods=["GET"])
def list_patterns():
    """Get list of all supported patterns with examples."""
    patterns = []
    examples = get_example_patterns()
    
    for ptype in get_supported_patterns():
        info = get_pattern_info(ptype)
        patterns.append({
            "type": ptype,
            "name": info.get("name", ptype.replace("_", " ").title()),
            "difficulty": info.get("difficulty", "Unknown"),
            "concepts": info.get("concepts", []),
            "example": examples.get(ptype, "")
        })
    
    return jsonify({
        "patterns": patterns,
        "total": len(patterns)
    })


@app.route("/api/languages", methods=["GET"])
def list_languages():
    """Get list of supported programming languages."""
    return jsonify({
        "languages": get_supported_languages(),
        "default": "python"
    })


@app.route("/api/examples", methods=["GET"])
def get_examples():
    """Get example patterns for testing."""
    return jsonify(get_example_patterns())


@app.route("/api/analyze", methods=["POST"])
def analyze():
    """Analyze a pattern without generating code."""
    try:
        data = request.json
        pattern = data.get("pattern", "")
        
        if not pattern:
            return jsonify({"error": "No pattern provided"}), 400
        
        quality = analyze_pattern_quality(pattern)
        ptype, n, sym = detect_pattern(pattern)
        info = get_pattern_info(ptype) if ptype != "INVALID" else {}
        
        return jsonify({
            "detected_type": ptype,
            "pattern_name": info.get("name", "Unknown"),
            "rows": n,
            "symbol": sym,
            "quality": quality
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/variations", methods=["POST"])
def get_variations():
    """Generate variations of a pattern."""
    try:
        data = request.json
        pattern = data.get("pattern", "")
        
        ptype, n, sym = detect_pattern(pattern)
        if ptype == "INVALID":
            return jsonify({"error": "Invalid pattern", "variations": []}), 400
        
        variations = []
        symbols = ["*", "#", "@", "+", "●", "■"]
        sizes = [max(3, n-2), n, min(10, n+2)]
        
        for size in sizes:
            for symbol in symbols[:2]:
                code = generate_code(ptype, size, symbol, "python")
                # Execute to get output
                try:
                    import sys
                    from io import StringIO
                    old_stdout = sys.stdout
                    sys.stdout = StringIO()
                    exec(code)
                    output = sys.stdout.getvalue().strip()
                    sys.stdout = old_stdout
                except:
                    output = "Error generating preview"
                
                variations.append({
                    "name": f"Size {size} ({symbol})",
                    "size": size,
                    "symbol": symbol,
                    "pattern": output
                })
        
        return jsonify({
            "pattern_type": ptype,
            "variations": variations[:6]  # Return max 6 variations
        })
        
    except Exception as e:
        return jsonify({"error": str(e), "variations": []}), 500


@app.route("/api/challenge", methods=["GET"])
def get_challenge():
    """Get a random pattern challenge."""
    examples = get_example_patterns()
    difficulties = {
        "Easy": ["INCREASING", "DECREASING", "VERTICAL", "SQUARE", "NUMBER_INC"],
        "Medium": ["PYRAMID", "INV_PYRAMID", "RIGHT_TRIANGLE", "FLOYD_TRIANGLE", "HOLLOW_RECTANGLE"],
        "Hard": ["DIAMOND", "HOLLOW_PYRAMID", "BUTTERFLY", "PASCAL_TRIANGLE", "SANDGLASS"]
    }
    
    difficulty = request.args.get("difficulty", "Easy")
    pattern_types = difficulties.get(difficulty, difficulties["Easy"])
    
    ptype = random.choice(pattern_types)
    info = get_pattern_info(ptype)
    
    # Generate the pattern output
    example = examples.get(ptype, "")
    if not example:
        code = generate_code(ptype, 5, "*", "python")
        try:
            import sys
            from io import StringIO
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            exec(code)
            example = sys.stdout.getvalue().strip()
            sys.stdout = old_stdout
        except:
            example = examples.get("INCREASING", "*\n**\n***")
    
    challenge_id = f"{ptype}_{random.randint(1000, 9999)}"
    
    return jsonify({
        "id": challenge_id,
        "challenge_id": challenge_id,
        "pattern_type": ptype,
        "name": info.get("name", ptype),
        "pattern_name": info.get("name", ptype),
        "difficulty": difficulty,
        "target_output": example,
        "hints": [
            f"This is a {info.get('name', ptype)} pattern",
            f"Difficulty: {difficulty}",
            f"Concepts: {', '.join(info.get('concepts', ['Loops']))}"
        ],
        "time_limit": {"Easy": 300, "Medium": 600, "Hard": 900}.get(difficulty, 300)
    })


@app.route("/api/challenge/verify", methods=["POST"])
def verify_challenge():
    """Verify user's solution to a challenge."""
    try:
        data = request.json
        user_code = data.get("user_code", "") or data.get("code", "")
        challenge_id = data.get("challenge_id", "")
        
        if not user_code:
            return jsonify({"correct": False, "error": "No code provided"})
        
        # Extract pattern type from challenge_id
        ptype = challenge_id.split("_")[0] if challenge_id else "INCREASING"
        
        # Get expected output
        examples = get_example_patterns()
        target_output = examples.get(ptype, "")
        
        if not target_output:
            code = generate_code(ptype, 5, "*", "python")
            try:
                import sys
                from io import StringIO
                old_stdout = sys.stdout
                sys.stdout = StringIO()
                exec(code)
                target_output = sys.stdout.getvalue().strip()
                sys.stdout = old_stdout
            except:
                target_output = "*\n**\n***"
        
        # Execute user code safely
        try:
            import sys
            from io import StringIO
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            
            # Add timeout and restricted exec
            exec(user_code, {"__builtins__": {"print": print, "range": range, "str": str, "chr": chr, "int": int}})
            
            user_output = sys.stdout.getvalue().strip()
            sys.stdout = old_stdout
            
            # Compare outputs (normalize whitespace)
            target_normalized = '\n'.join(line.rstrip() for line in target_output.strip().split('\n'))
            user_normalized = '\n'.join(line.rstrip() for line in user_output.strip().split('\n'))
            
            is_correct = target_normalized == user_normalized
            
            return jsonify({
                "correct": is_correct,
                "success": is_correct,
                "user_output": user_output,
                "expected_output": target_output,
                "message": "🎉 Correct! Great job!" if is_correct else "Not quite right. Check your output.",
                "score": 100 if is_correct else 0
            })
            
        except Exception as e:
            return jsonify({
                "correct": False,
                "success": False,
                "error": f"Code execution error: {str(e)}",
                "user_output": "",
                "score": 0
            })
            
    except Exception as e:
        return jsonify({"correct": False, "success": False, "error": str(e)})


@app.route("/api/execute", methods=["POST"])
def execute_code():
    """Execute Python code and return output."""
    try:
        data = request.json
        code = data.get("code", "")
        
        if not code:
            return jsonify({"error": "No code provided"}), 400
        
        import sys
        from io import StringIO
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        try:
            # Restricted execution
            allowed_builtins = {
                "print": print, "range": range, "str": str, "chr": chr,
                "int": int, "len": len, "abs": abs, "min": min, "max": max
            }
            exec(code, {"__builtins__": allowed_builtins})
            output = sys.stdout.getvalue()
            sys.stdout = old_stdout
            
            return jsonify({
                "success": True,
                "output": output,
                "error": None
            })
            
        except Exception as e:
            sys.stdout = old_stdout
            return jsonify({
                "success": False,
                "output": "",
                "error": str(e)
            })
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/download", methods=["POST"])
def download_code():
    """Download generated code as a file."""
    try:
        data = request.json
        code = data.get("code", "")
        language = data.get("language", "python")
        filename = data.get("filename", "pattern")
        
        extensions = {
            "python": ".py",
            "java": ".java",
            "cpp": ".cpp",
            "javascript": ".js"
        }
        
        ext = extensions.get(language, ".txt")
        full_filename = f"{filename}{ext}"
        
        buffer = io.BytesIO()
        buffer.write(code.encode('utf-8'))
        buffer.seek(0)
        
        return send_file(
            buffer,
            as_attachment=True,
            download_name=full_filename,
            mimetype='text/plain'
        )
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/natural-language", methods=["POST"])
def natural_language_to_pattern():
    """Convert natural language description to pattern."""
    try:
        data = request.json
        description = data.get("description", "").lower()
        
        if not description.strip():
            return jsonify({"error": "Please provide a description"}), 400
        
        # Simple keyword matching for pattern detection
        pattern_keywords = {
            "PYRAMID": ["pyramid", "triangle center", "centered triangle", "mountain"],
            "DIAMOND": ["diamond", "rhombus", "kite"],
            "INCREASING": ["right triangle", "increasing", "staircase", "steps up"],
            "DECREASING": ["inverted triangle", "decreasing", "steps down"],
            "SQUARE": ["square", "box", "filled box"],
            "RECTANGLE": ["rectangle", "filled rectangle"],
            "HOLLOW_RECTANGLE": ["hollow rectangle", "empty box", "border box", "frame"],
            "HOLLOW_PYRAMID": ["hollow pyramid", "empty pyramid", "pyramid border"],
            "BUTTERFLY": ["butterfly", "bow", "hourglass horizontal"],
            "SANDGLASS": ["sandglass", "hourglass", "timer"],
            "ARROW_RIGHT": ["arrow", "pointer", "chevron"],
            "PLUS": ["plus", "cross", "+"],
            "NUMBER_INC": ["number triangle", "123", "numbers increasing", "number"],
            "FLOYD_TRIANGLE": ["floyd", "sequential numbers", "counting triangle"],
            "PASCAL_TRIANGLE": ["pascal", "binomial", "combination triangle"],
            "HEART": ["heart", "love"],
            "STAR": ["star", "asterisk pattern"]
        }
        
        detected_type = "INCREASING"  # Default
        confidence = "Medium"
        
        for ptype, keywords in pattern_keywords.items():
            if any(kw in description for kw in keywords):
                detected_type = ptype
                confidence = "High"
                break
        
        # Extract size if mentioned
        size = 5
        import re
        size_match = re.search(r'(\d+)\s*(rows?|lines?|size|height)?', description)
        if size_match:
            size = min(15, max(3, int(size_match.group(1))))
        
        # Extract symbol if mentioned
        symbol = "*"
        if "hash" in description or "#" in description:
            symbol = "#"
        elif "at" in description or "@" in description:
            symbol = "@"
        elif "dollar" in description or "$" in description:
            symbol = "$"
        
        # Generate the pattern
        code = generate_code(detected_type, size, symbol, "python")
        info = get_pattern_info(detected_type)
        
        # Execute to get preview
        try:
            import sys
            from io import StringIO
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            exec(code)
            pattern = sys.stdout.getvalue().strip()
            sys.stdout = old_stdout
        except:
            pattern = "Preview not available"
        
        return jsonify({
            "success": True,
            "pattern_type": detected_type,
            "pattern_name": info.get("name", detected_type),
            "size": size,
            "symbol": symbol,
            "pattern": pattern,
            "code": code,
            "confidence": confidence
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/tips/<pattern_type>", methods=["GET"])
def get_tips(pattern_type: str):
    """Get learning tips for a specific pattern type."""
    tips = get_learning_tips(pattern_type.upper())
    info = get_pattern_info(pattern_type.upper())
    
    return jsonify({
        "pattern_type": pattern_type.upper(),
        "pattern_name": info.get("name", pattern_type),
        "tips": tips,
        "concepts": info.get("concepts", [])
    })


@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint for monitoring."""
    return jsonify({
        "status": "healthy",
        "version": "2.0.0",
        "features": [
            "20+ pattern types",
            "4 programming languages",
            "Pattern challenges",
            "Code execution",
            "Natural language input",
            "Pattern variations"
        ]
    })


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
