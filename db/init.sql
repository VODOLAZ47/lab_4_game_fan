CREATE TABLE IF NOT EXISTS roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS heroes (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    role_id INTEGER NOT NULL REFERENCES roles(id) ON DELETE CASCADE,
    difficulty VARCHAR(50) NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS news (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    tag VARCHAR(50) NOT NULL
);

INSERT INTO roles (name) VALUES
    ('Initiator'),
    ('Control'),
    ('Assassin'),
    ('Caster')
ON CONFLICT (name) DO NOTHING;

INSERT INTO heroes (name, role_id, difficulty, description)
SELECT 'Abrams', r.id, 'Medium', 'Тяжёлый герой ближнего давления и инициации боя.'
FROM roles r
WHERE r.name = 'Initiator'
ON CONFLICT (name) DO NOTHING;

INSERT INTO heroes (name, role_id, difficulty, description)
SELECT 'Dynamo', r.id, 'Medium', 'Герой контроля пространства и координации командной игры.'
FROM roles r
WHERE r.name = 'Control'
ON CONFLICT (name) DO NOTHING;

INSERT INTO heroes (name, role_id, difficulty, description)
SELECT 'Wraith', r.id, 'High', 'Мобильный герой для давления и быстрого устранения целей.'
FROM roles r
WHERE r.name = 'Assassin'
ON CONFLICT (name) DO NOTHING;

INSERT INTO heroes (name, role_id, difficulty, description)
SELECT 'Seven', r.id, 'Medium', 'Герой способностей и контроля темпа сражения.'
FROM roles r
WHERE r.name = 'Caster'
ON CONFLICT (name) DO NOTHING;

INSERT INTO news (title, content, tag) VALUES
    ('Запуск контейнерной архитектуры', 'Добавлены frontend, backend и PostgreSQL в Docker Compose.', 'docker'),
    ('Подключение ORM', 'Backend использует SQLAlchemy для работы с PostgreSQL.', 'backend'),
    ('Следующий этап', 'Далее frontend будет получать данные по API из backend.', 'api')
ON CONFLICT DO NOTHING;