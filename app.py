from flask import Flask, render_template_string, request, send_file
import os
import zipfile
import tempfile

app = Flask(__name__)

# Template simples em HTML
HTML_FORM = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Gerador de ZIP</title>
</head>
<body style="font-family: Arial, sans-serif; margin: 50px;">
    <h2>Compactar Pasta em ZIP</h2>
    <form method="post">
        <label>Digite o caminho completo da pasta:</label><br><br>
        <input type="text" name="folder" size="60" required>
        <br><br>
        <button type="submit">Gerar ZIP</button>
    </form>
    {% if download_link %}
        <p><a href="{{ download_link }}">📦 Baixar Arquivo ZIP</a></p>
    {% elif error %}
        <p style="color:red;">❌ {{ error }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        folder = request.form["folder"]

        if not os.path.isdir(folder):
            return render_template_string(HTML_FORM, error=f"A pasta '{folder}' não existe!", download_link=None)

        # Criar arquivo ZIP temporário
        temp_zip = tempfile.NamedTemporaryFile(delete=False, suffix=".zip")
        temp_zip.close()

        with zipfile.ZipFile(temp_zip.name, "w", zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, folder)
                    zipf.write(file_path, arcname)

        return send_file(temp_zip.name, as_attachment=True, download_name="projeto.zip")

    return render_template_string(HTML_FORM, error=None, download_link=None)


if __name__ == "__main__":
    app.run(debug=True)
