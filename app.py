from flask import Flask, request, jsonify
import pymysql, os

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host=os.environ.get('DB_HOST', 'db'),
        user=os.environ.get('DB_USER', 'app_user'),
        password=os.environ.get('DB_PASS', 'AppPass123!'),
        database=os.environ.get('DB_NAME', 'todo_db')
    )

@app.route('/')
def home():
    return "<h1>מערכת ניהול משימות פעילה!</h1><p>גש ל-<code>/tasks</code> כדי לראות משימות.</p>"

@app.route('/tasks', methods=['GET', 'POST'])
def tasks():
    conn = get_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    if request.method == 'POST':
        title = request.json.get('title')
        cat_id = request.json.get('category_id', 1)
        cursor.execute("INSERT INTO tasks (title, category_id) VALUES (%s, %s)", (title, cat_id))
        conn.commit()
        conn.close()
        return jsonify({"status": "created"}), 201
    
    cursor.execute("SELECT t.id, t.title, c.name as category FROM tasks t LEFT JOIN categories c ON t.category_id = c.id")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
