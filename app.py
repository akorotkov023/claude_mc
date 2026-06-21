from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTTP Headers Inspector</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            min-height: 100vh;
            padding: 2rem;
        }
        h1 {
            font-size: 1.75rem;
            font-weight: 700;
            color: #38bdf8;
            margin-bottom: 0.5rem;
        }
        .subtitle {
            color: #64748b;
            margin-bottom: 2rem;
            font-size: 0.9rem;
        }
        .card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            overflow: hidden;
        }
        .card-header {
            background: #0f172a;
            padding: 0.75rem 1.25rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            border-bottom: 1px solid #334155;
        }
        table { width: 100%; border-collapse: collapse; }
        tr:not(:last-child) { border-bottom: 1px solid #1e293b; }
        td {
            padding: 0.75rem 1.25rem;
            font-size: 0.875rem;
            vertical-align: top;
        }
        .key {
            color: #7dd3fc;
            font-weight: 600;
            width: 35%;
            white-space: nowrap;
        }
        .value { color: #cbd5e1; word-break: break-all; }
        tr:nth-child(even) { background: #172033; }
        .count {
            display: inline-block;
            background: #0369a1;
            color: #bae6fd;
            border-radius: 99px;
            padding: 0.1rem 0.6rem;
            font-size: 0.75rem;
            margin-left: 0.5rem;
            font-weight: 600;
        }
    </style>
</head>
<body>
    <h1>🔍 HTTP Headers Inspector</h1>
    <p class="subtitle">{{ method }} {{ path }} — {{ count }} headers received</p>
    <div class="card">
        <div class="card-header">
            Request Headers <span class="count">{{ count }}</span>
        </div>
        <table>
            {% for key, value in headers %}
            <tr>
                <td class="key">{{ key }}</td>
                <td class="value">{{ value }}</td>
            </tr>
            {% endfor %}
        </table>
    </div>
</body>
</html>
"""

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def show_headers(path):
    headers = sorted(request.headers.items())
    return render_template_string(
        HTML_TEMPLATE,
        headers=headers,
        count=len(headers),
        method=request.method,
        path="/" + path if path else "/",
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
