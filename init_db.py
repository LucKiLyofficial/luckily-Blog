import pymysql

def init_database():
    # 建立连接时不指定 database，先建库
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='Abc12345',
        charset='utf8mb4'
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS myblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    conn.commit()
    conn.close()

    # 连到 myblog 建表
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='Abc12345',
        database='myblog',
        charset='utf8mb4'
    )
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
            content TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 插入第一篇英文测试文章
    cursor.execute("INSERT INTO articles (title, content) VALUES ('First Post', 'Hello from my real blog!')")
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_database()