<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Documentação - WolfCloud</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <nav class="navbar">
    <a class="brand" href="/">Wolf<span>Cloud</span></a>
    <div class="nav-actions"><a class="button button-small" href="/dashboard">Painel</a></div>
  </nav>
  <main class="hero">
    <p class="eyebrow">Documentação</p>
    <h1>Comece em minutos</h1>
    <article class="feature-card" style="text-align:left">
      <h2>Instalação local</h2>
      <ol>
        <li>Instale Python 3.10 ou superior.</li>
        <li>Execute <code>pip install -r requirements.txt</code>.</li>
        <li>Copie <code>.env.example</code> para <code>.env</code>.</li>
        <li>Execute <code>python backend.py</code>.</li>
      </ol>
      <h2>API</h2>
      <p><code>GET /api/bots</code> lista os bots do usuário autenticado.</p>
      <p><code>POST /api/bots</code> cria um bot com JSON <code>{"name":"Meu bot"}</code>.</p>
    </article>
  </main>
</body>
</html>
