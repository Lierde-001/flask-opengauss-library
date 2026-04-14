-- 创建图书表
CREATE TABLE books (
                       book_id SERIAL PRIMARY KEY,
                       title VARCHAR(100) NOT NULL,
                       author VARCHAR(50),
                       price DECIMAL(10, 2),
                       stock INT DEFAULT 1
);