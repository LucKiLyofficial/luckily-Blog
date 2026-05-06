from flask import Flask, render_template_string, request, redirect, url_for
import pymysql

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='Abc12345',
        database='myblog',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def home():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT title, content, created_at FROM articles ORDER BY id DESC")
    articles = cursor.fetchall()
    db.close()
    return render_template_string('''
        <h1>My Blog</h1>
        <hr>
        {% for a in articles %}
            <div style="margin:10px 0; padding:10px; border:1px solid #ddd;">
                <h2>{{ a.title }}</h2>
                <p>{{ a.content }}</p>
                <small>{{ a.created_at }}</small>
            </div>
        {% else %}
            <p>No articles yet.</p>
        {% endfor %}
    ''', articles=articles)

if __name__ == '__main__':
    app.run(debug=False, port=5000)