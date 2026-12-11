db = db.getSiblingDB('todo_db');
db.tasks.insertMany([
  { title: 'Ôn tập Git branch và merge', done: true },
  { title: 'Chạy Project 1 PHP 5 + MySQL', done: false },
  { title: 'Chạy Project 2 Python + Nginx + MongoDB', done: false }
]);
