const http = require('http');

const server = http.createServer((req, res) => {
  const start = Date.now();
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  const end = Date.now();
  res.end(String(end - start));
});

server.listen(8080, () => {
  console.log("Server running on http://localhost:8080");
});
