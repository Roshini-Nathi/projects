
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

CREATE TABLE resumes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    skills TEXT,
    experience VARCHAR(50),
    education TEXT,
    resume_text TEXT,
    category VARCHAR(100),
    image_path VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
