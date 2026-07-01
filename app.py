from flask import Flask, render_template_string

app = Flask(__name__)

# ★ここをクリックしたいスタジオのURLに変更してください★
STUDIO_COMMENT_URL = "https://scratch.mit.edu/"

@app.route('/')
def home():
    # Codespacesの中で開くのではなく、Scratch公式のタブを新しく開くための画面
    html_content = f"""
    <!DOCTYPE html>
    <html lang="ja">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Scratch</title>
        <style>
            body {{ font-family: sans-serif; text-align: center; background: #e0f7fa; padding-top: 50px; }}
            .btn {{
                display: inline-block;
                background-color: #ff9800;
                color: white;
                padding: 15px 30px;
                border-radius: 25px;
                text-decoration: none;
                font-weight: bold;
                font-size: 18px;
            }}
        </style>
    </head>
    <body>
        <h1>Scratch Room</h1>
        <p>ボタンを2回押して、scratchを開きます。</p>
        <!-- target="_blank" を使うことで、別タブで直接開けます -->
        <a href="{STUDIO_COMMENT_URL}" target="_blank" class="btn">scratchを開く</a>
    </body>
    </html>
    """
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
