// Задание 5. API для получения заметок с обработкой данных.
// Запуск: node server.js  (по умолчанию http://localhost:3185)
'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');
const { DatabaseSync } = require('node:sqlite');

const PORT = Number(process.env.PORT || 3185);
const ROOT = __dirname;
const DB_PATH = path.join(ROOT, 'api.db');

const db = new DatabaseSync(DB_PATH);
db.exec(`
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  login TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS notes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  content TEXT NOT NULL,
  id_user INTEGER NOT NULL REFERENCES users(id),
  created_at TEXT NOT NULL
);
`);

function seed() {
    const count = db.prepare('SELECT COUNT(*) AS c FROM users').get().c;
    if (count > 0) return;
    const users = ['user25', 'analitik', 'inzhener'];
    const insUser = db.prepare('INSERT INTO users (login) VALUES (?)');
    users.forEach((u) => insUser.run(u));
    const notes = [
        ['Конференция ИТ', 'Обсуждение вопросов интеграции информационных систем и импортозамещения ПО.', 1, '2027-03-15'],
        ['Инвентаризация склада', 'Сверить остатки материалов со спецификацией и зафиксировать расхождения.', 2, '2027-04-02'],
        ['Проверка расценок', 'Актуализировать цены на комплектующие перед запуском нового заказа.', 1, '2027-04-09'],
        ['Согласование упаковки', 'Уточнить требования к маркировке готовой продукции для отгрузки.', 3, '2027-04-14'],
        ['Отчёт по смене', 'Зафиксировать выполненные технологические операции и время их выполнения.', 2, '2027-04-21'],
    ];
    const insNote = db.prepare('INSERT INTO notes (title, content, id_user, created_at) VALUES (?, ?, ?, ?)');
    notes.forEach((n) => insNote.run(...n));
}
seed();

function json(res, status, obj) {
    const body = JSON.stringify(obj);
    res.writeHead(status, {
        'Content-Type': 'application/json; charset=utf-8',
        'Content-Length': Buffer.byteLength(body),
        'Cache-Control': 'no-store',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type, X-Simulate-Error',
    });
    res.end(body);
}

function parsePositiveInt(value) {
    if (value === null || value === undefined || value === '') return null;
    if (!/^\d+$/.test(String(value))) return NaN;
    const n = Number(value);
    return n > 0 ? n : NaN;
}

function getNotes(id, limit) {
    const sql = `
    SELECT n.id,
           n.title || ' - ' || u.login AS title_user,
           n.content,
           strftime('%d.%m.%Y', n.created_at) AS formatted_date
    FROM notes n
    JOIN users u ON u.id = n.id_user
    WHERE (? IS NULL OR n.id = ?)
    ORDER BY n.id
    LIMIT ?
  `;
    return db.prepare(sql).all(id, id, limit);
}

const server = http.createServer((req, res) => {
    try {
        if (req.method === 'OPTIONS') {
            res.writeHead(204, {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type, X-Simulate-Error',
            });
            return res.end();
        }
        const url = new URL(req.url, 'http://localhost');
        if (url.pathname === '/api/health' && req.method === 'GET') {
            return json(res, 200, { status: 'ok', service: 'notes-api' });
        }
        if (url.pathname === '/api/notes') {
            if (req.method !== 'GET') return json(res, 400, { error: 'Метод не поддерживается. Используйте GET' });

            // Служебный режим для проверки обработки внутренней ошибки (тест 500)
            if (url.searchParams.get('simulate_error') === '1' || req.headers['x-simulate-error'] === '1') {
                throw new Error('Ошибка подключения к базе данных');
            }

            const id = parsePositiveInt(url.searchParams.get('id'));
            const limit = parsePositiveInt(url.searchParams.get('limit'));
            if (Number.isNaN(id)) return json(res, 400, { error: 'Параметр id должен быть положительным целым числом' });
            if (Number.isNaN(limit)) return json(res, 400, { error: 'Параметр limit должен быть положительным целым числом' });
            const rows = getNotes(id === null ? null : id, limit === null ? 100 : limit);
            return json(res, 200, rows);
        }
        return json(res, 404, { error: 'Эндпоинт не найден' });
    } catch (e) {
        console.error(e);
        return json(res, 500, { error: 'Ошибка подключения к базе данных' });
    }
});

server.listen(PORT, () => {
    console.log('API запущено: http://localhost:' + PORT + '/api/notes');
});
