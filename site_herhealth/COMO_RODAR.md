# Como rodar o site HerHealth

Feito com **Python (Flask)**, **HTML** e **CSS**. Não usa JavaScript (a faixa que corre na página inicial é animada só com CSS). As fontes vêm do Google Fonts, então precisa de internet para aparecerem; sem internet o site usa fontes parecidas do sistema.

## Passo a passo

1. Instale o Python 3 (se ainda não tiver).
2. Abra o terminal dentro da pasta `site_herhealth`.
3. Instale o Flask:
   ```
   pip install -r requirements.txt
   ```
4. Rode o site:
   ```
   python app.py
   ```
5. Abra no navegador: http://127.0.0.1:5000

## Estrutura

```
site_herhealth/
├── app.py              # rotas do site e lógica do chatbot
├── dados.py            # usuárias, categorias, postagens e comentários fictícios
├── requirements.txt
├── templates/          # páginas HTML (Jinja)
│   ├── base.html       # topo, menu e rodapé
│   ├── index.html      # lista de postagens + filtro por categoria
│   ├── postagem.html   # postagem com comentários e respostas
│   ├── chatbot.html    # conversa com o chatbot
│   ├── sobre.html
│   └── 404.html
└── static/css/style.css
```

## O que funciona

- Lista de postagens com filtro por categoria (UC01 e UC02)
- Página da postagem com comentários e respostas fictícios (UC01)
- Chatbot sem login (UC03 e UC04): começa perguntando como pode ajudar e sempre responde que ainda não tem dados para se basear (UC05 parcial). A conversa fica salva na sessão do navegador e o botão "Nova conversa" recomeça do zero (UC07).

## O que ainda não foi feito

Cadastro e login (UC08 e UC09), publicar, comentar e curtir de verdade (UC10 a UC13), área da moderadora (UC14 a UC16), alerta de urgência e orientação real do chatbot (UC05 e UC06) e banco de dados. Por enquanto os dados ficam em `dados.py`, usando os mesmos nomes de campos do MER.

## Problema conhecido

Se o chatbot foi aberto numa versão antiga do site, a saudação antiga pode continuar aparecendo, porque a conversa fica guardada na sessão do navegador. Clique em "Nova conversa" (ou use uma aba anônima) para recomeçar.
