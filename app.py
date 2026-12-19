

import os
import ast
import operator

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# TOOL 1: Safe calculator
def calculator(expression: str) -> str:
    """Calculate a mathematical expression using basic arithmetic.

    Args:
        expression: Mathematical expression such as 25 * 4.
    """
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")
    return str(evaluate(tree.body))


# TOOL 2: Local information lookup
def information_lookup(topic: str) -> str:
    """Look up information in the local knowledge base.

    Args:
        topic: Subject to search for, such as Linux, Python, AI or cloud.
    """
    knowledge = {
        "linux": "Linux is an open-source operating system widely used on servers.",
        "python": "Python is a programming language used in automation, AI and web development.",
        "cloud": "Cloud computing provides computing resources over the internet.",
        "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "network": "A computer network connects devices so they can communicate and share resources."
    }

    topic = topic.lower().strip()

    for keyword, information in knowledge.items():
        if keyword in topic:
            return information

    return "No matching information found in the local knowledge base."


# AGENT: Gemini chooses and executes the appropriate tools
def run_agent(user_message):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[calculator, information_lookup],
                temperature=0.2
            )
        )

        return response.text or "The assistant returned no text."

    except Exception:
        app.logger.exception("Gemini agent execution failed")
        return "The AI request failed. Check the server logs for details."


# WEB INTERFACE
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Agentic AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 750px;
            margin: 50px auto;
            padding: 20px;
            background: #f2f5f9;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px #0001;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            box-sizing: border-box;
        }
        button {
            background: #1769aa;
            color: white;
            border: 0;
            padding: 12px 25px;
            margin-top: 10px;
            cursor: pointer;
        }
        .answer {
            background: #edf5ff;
            padding: 15px;
            margin-top: 20px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Agentic AI Assistant</h1>
    <p>Powered by Google Gemini.</p>
    <p>Available tools: Calculator and Information Lookup.</p>

    <form method="POST">
        <textarea name="message"
        placeholder="Example: Calculate 25 * 4"
        required></textarea>
        <br>
        <button type="submit">Ask AI Assistant</button>
    </form>

    {% if answer %}
    <div class="answer">
        <h3>Assistant Response</h3>
        {{ answer }}
    </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            answer = run_agent(message)

    return render_template_string(PAGE, answer=answer)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

import os
import ast
import operator

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# TOOL 1: Safe calculator
def calculator(expression: str) -> str:
    """Calculate a mathematical expression using basic arithmetic.

    Args:
        expression: Mathematical expression such as 25 * 4.
    """
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")
    return str(evaluate(tree.body))


# TOOL 2: Local information lookup
def information_lookup(topic: str) -> str:
    """Look up information in the local knowledge base.

    Args:
        topic: Subject to search for, such as Linux, Python, AI or cloud.
    """
    knowledge = {
        "linux": "Linux is an open-source operating system widely used on servers.",
        "python": "Python is a programming language used in automation, AI and web development.",
        "cloud": "Cloud computing provides computing resources over the internet.",
        "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "network": "A computer network connects devices so they can communicate and share resources."
    }

    topic = topic.lower().strip()

    for keyword, information in knowledge.items():
        if keyword in topic:
            return information

    return "No matching information found in the local knowledge base."


# AGENT: Gemini chooses and executes the appropriate tools
def run_agent(user_message):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[calculator, information_lookup],
                temperature=0.2
            )
        )

        return response.text or "The assistant returned no text."

    except Exception:
        app.logger.exception("Gemini agent execution failed")
        return "The AI request failed. Check the server logs for details."


# WEB INTERFACE
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Agentic AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 750px;
            margin: 50px auto;
            padding: 20px;
            background: #f2f5f9;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px #0001;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            box-sizing: border-box;
        }
        button {
            background: #1769aa;
            color: white;
            border: 0;
            padding: 12px 25px;
            margin-top: 10px;
            cursor: pointer;
        }
        .answer {
            background: #edf5ff;
            padding: 15px;
            margin-top: 20px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Agentic AI Assistant</h1>
    <p>Powered by Google Gemini.</p>
    <p>Available tools: Calculator and Information Lookup.</p>

    <form method="POST">
        <textarea name="message"
        placeholder="Example: Calculate 25 * 4"
        required></textarea>
        <br>
        <button type="submit">Ask AI Assistant</button>
    </form>

    {% if answer %}
    <div class="answer">
        <h3>Assistant Response</h3>
        {{ answer }}
    </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            answer = run_agent(message)

    return render_template_string(PAGE, answer=answer)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

import os
import ast
import operator

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# TOOL 1: Safe calculator
def calculator(expression: str) -> str:
    """Calculate a mathematical expression using basic arithmetic.

    Args:
        expression: Mathematical expression such as 25 * 4.
    """
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")
    return str(evaluate(tree.body))


# TOOL 2: Local information lookup
def information_lookup(topic: str) -> str:
    """Look up information in the local knowledge base.

    Args:
        topic: Subject to search for, such as Linux, Python, AI or cloud.
    """
    knowledge = {
        "linux": "Linux is an open-source operating system widely used on servers.",
        "python": "Python is a programming language used in automation, AI and web development.",
        "cloud": "Cloud computing provides computing resources over the internet.",
        "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "network": "A computer network connects devices so they can communicate and share resources."
    }

    topic = topic.lower().strip()

    for keyword, information in knowledge.items():
        if keyword in topic:
            return information

    return "No matching information found in the local knowledge base."


# AGENT: Gemini chooses and executes the appropriate tools
def run_agent(user_message):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[calculator, information_lookup],
                temperature=0.2
            )
        )

        return response.text or "The assistant returned no text."

    except Exception:
        app.logger.exception("Gemini agent execution failed")
        return "The AI request failed. Check the server logs for details."


# WEB INTERFACE
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Agentic AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 750px;
            margin: 50px auto;
            padding: 20px;
            background: #f2f5f9;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px #0001;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            box-sizing: border-box;
        }
        button {
            background: #1769aa;
            color: white;
            border: 0;
            padding: 12px 25px;
            margin-top: 10px;
            cursor: pointer;
        }
        .answer {
            background: #edf5ff;
            padding: 15px;
            margin-top: 20px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Agentic AI Assistant</h1>
    <p>Powered by Google Gemini.</p>
    <p>Available tools: Calculator and Information Lookup.</p>

    <form method="POST">
        <textarea name="message"
        placeholder="Example: Calculate 25 * 4"
        required></textarea>
        <br>
        <button type="submit">Ask AI Assistant</button>
    </form>

    {% if answer %}
    <div class="answer">
        <h3>Assistant Response</h3>
        {{ answer }}
    </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            answer = run_agent(message)

    return render_template_string(PAGE, answer=answer)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

import os
import ast
import operator

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# TOOL 1: Safe calculator
def calculator(expression: str) -> str:
    """Calculate a mathematical expression using basic arithmetic.

    Args:
        expression: Mathematical expression such as 25 * 4.
    """
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")
    return str(evaluate(tree.body))


# TOOL 2: Local information lookup
def information_lookup(topic: str) -> str:
    """Look up information in the local knowledge base.

    Args:
        topic: Subject to search for, such as Linux, Python, AI or cloud.
    """
    knowledge = {
        "linux": "Linux is an open-source operating system widely used on servers.",
        "python": "Python is a programming language used in automation, AI and web development.",
        "cloud": "Cloud computing provides computing resources over the internet.",
        "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "network": "A computer network connects devices so they can communicate and share resources."
    }

    topic = topic.lower().strip()

    for keyword, information in knowledge.items():
        if keyword in topic:
            return information

    return "No matching information found in the local knowledge base."


# AGENT: Gemini chooses and executes the appropriate tools
def run_agent(user_message):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[calculator, information_lookup],
                temperature=0.2
            )
        )

        return response.text or "The assistant returned no text."

    except Exception:
        app.logger.exception("Gemini agent execution failed")
        return "The AI request failed. Check the server logs for details."


# WEB INTERFACE
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Agentic AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 750px;
            margin: 50px auto;
            padding: 20px;
            background: #f2f5f9;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px #0001;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            box-sizing: border-box;
        }
        button {
            background: #1769aa;
            color: white;
            border: 0;
            padding: 12px 25px;
            margin-top: 10px;
            cursor: pointer;
        }
        .answer {
            background: #edf5ff;
            padding: 15px;
            margin-top: 20px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Agentic AI Assistant</h1>
    <p>Powered by Google Gemini.</p>
    <p>Available tools: Calculator and Information Lookup.</p>

    <form method="POST">
        <textarea name="message"
        placeholder="Example: Calculate 25 * 4"
        required></textarea>
        <br>
        <button type="submit">Ask AI Assistant</button>
    </form>

    {% if answer %}
    <div class="answer">
        <h3>Assistant Response</h3>
        {{ answer }}
    </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            answer = run_agent(message)

    return render_template_string(PAGE, answer=answer)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

import os
import ast
import operator

from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# TOOL 1: Safe calculator
def calculator(expression: str) -> str:
    """Calculate a mathematical expression using basic arithmetic.

    Args:
        expression: Mathematical expression such as 25 * 4.
    """
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")
    return str(evaluate(tree.body))


# TOOL 2: Local information lookup
def information_lookup(topic: str) -> str:
    """Look up information in the local knowledge base.

    Args:
        topic: Subject to search for, such as Linux, Python, AI or cloud.
    """
    knowledge = {
        "linux": "Linux is an open-source operating system widely used on servers.",
        "python": "Python is a programming language used in automation, AI and web development.",
        "cloud": "Cloud computing provides computing resources over the internet.",
        "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
        "network": "A computer network connects devices so they can communicate and share resources."
    }

    topic = topic.lower().strip()

    for keyword, information in knowledge.items():
        if keyword in topic:
            return information

    return "No matching information found in the local knowledge base."


# AGENT: Gemini chooses and executes the appropriate tools
def run_agent(user_message):
    if client is None:
        return "Gemini API key is not configured."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                tools=[calculator, information_lookup],
                temperature=0.2
            )
        )

        return response.text or "The assistant returned no text."

    except Exception:
        app.logger.exception("Gemini agent execution failed")
        return "The AI request failed. Check the server logs for details."


# WEB INTERFACE
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Agentic AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 750px;
            margin: 50px auto;
            padding: 20px;
            background: #f2f5f9;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 15px #0001;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            box-sizing: border-box;
        }
        button {
            background: #1769aa;
            color: white;
            border: 0;
            padding: 12px 25px;
            margin-top: 10px;
            cursor: pointer;
        }
        .answer {
            background: #edf5ff;
            padding: 15px;
            margin-top: 20px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Agentic AI Assistant</h1>
    <p>Powered by Google Gemini.</p>
    <p>Available tools: Calculator and Information Lookup.</p>

    <form method="POST">
        <textarea name="message"
        placeholder="Example: Calculate 25 * 4"
        required></textarea>
        <br>
        <button type="submit">Ask AI Assistant</button>
    </form>

    {% if answer %}
    <div class="answer">
        <h3>Assistant Response</h3>
        {{ answer }}
    </div>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            answer = run_agent(message)

    return render_template_string(PAGE, answer=answer)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

