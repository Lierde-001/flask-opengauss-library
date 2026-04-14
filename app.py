import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 数据库连接配置
DB_CONFIG = {
    'database': 'library_db',
    'user': 'zhangkai',
    'password': 'Library@999',  # 注意：面试时建议用环境变量代替硬编码
    'host': '121.36.25.35',     # 华为云 ECS 公网 IP
    'port': '26000',
}

def get_db_connection():
    """建立数据库连接 """
    conn = psycopg2.connect(**DB_CONFIG)
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM books')
    books = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', books=books)

@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        stock = request.form['stock']

        conn = get_db_connection()
        cur = conn.cursor()
        # 执行插入操作
        cur.execute('INSERT INTO books (title, author, stock) VALUES (%s, %s, %s)',
                    (title, author, stock))
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True)