# HerHealth – Saúde da Mulher

Projeto do 2º semestre de Análise e Desenvolvimento de Sistemas (ADS).

**Dupla:** Francis Oliveira e Fabiano Xavier
**Período:** 25/08/2026 a 11/12/2026

---

## Sobre o projeto

O **HerHealth** é um site informativo, no estilo de blog, sobre a saúde do sistema reprodutor feminino. Nele dá para ler textos sobre ciclo menstrual, infecções, endometriose, SOP, contracepção e menopausa, ver os comentários da comunidade e conversar com uma assistente virtual.

O diferencial é o **chatbot**: a pessoa conta o que está sentindo e, na versão final, ele vai indicar qual especialista procurar e com que urgência. Ele **não dá diagnóstico**, só orienta. O chatbot **não exige login**, para não criar barreira para quem tem vergonha de falar do assunto e para que a conversa não fique ligada ao nome de ninguém.

## Por que fizemos esse projeto

Muita gente ainda tem vergonha de falar sobre saúde íntima. Por isso, muitas mulheres convivem com cólicas fortes, sangramentos fora do normal ou dores achando que "é normal", ou não sabem a quem recorrer. Na internet tem muita informação, mas boa parte não tem fonte ou é falsa.

A ideia do HerHealth é ser um lugar acolhedor, com informação confiável e linguagem simples, que ajude a **espalhar conhecimento sobre saúde feminina** e a tratar o assunto com mais naturalidade.

## O que o site tem hoje (protótipo)

- **Blog** com postagens fictícias, separadas por categoria e com fonte
- **Filtro por categoria**
- **Comentários e respostas** fictícios em cada postagem
- **Chatbot sem login**: pergunta como pode ajudar e, por enquanto, sempre responde que ainda não tem dados para se basear. Tem o botão "Nova conversa".

## O que fica para a próxima versão

- Cadastro e login (maiores de 18 anos), para publicar, comentar e curtir
- Área da moderadora
- Banco de dados real (hoje os dados ficam no arquivo `dados.py`)
- Chatbot com orientação de verdade, usando a lista de sintomas e doenças e um serviço de IA

> **Aviso:** o site é só informativo. Não faz diagnóstico, não indica remédio e não substitui uma consulta médica.

## Arquivos da entrega

| Arquivo | O que tem |
|---|---|
| `README.md` | Este arquivo |
| `ROTEIRO_DO_PROJETO.txt` | Explicação de como o projeto foi criado e como funciona |
| `Documentacao_HerHealth.docx` | Documentação em um só arquivo: 1) objetivos e público-alvo, 2) MER conceitual, modelo lógico e dicionário de dados, 3) diagrama e casos de uso (com o que já está pronto no site) |
| `img/` | Imagens dos diagramas |
| `site_herhealth.zip` | Código do site (Python/Flask, HTML e CSS). O passo a passo para rodar está em `COMO_RODAR.md`, dentro do zip |

Os arquivos do Kanban (planejamento e cards para o Trello) são entregues separadamente.

---

## Conteúdos do semestre aplicados no projeto

Usamos três assuntos que vimos no semestre: **diagrama de casos de uso**, **MER** e **Kanban**. Um ajudou a montar o outro, e no fim todos viraram o site.

### Diagrama de casos de uso

Foi a primeira coisa que fizemos. Antes de pensar em banco ou em telas, precisávamos saber **quem** ia usar o site e **o que** cada pessoa podia fazer.

- **Atores:** Visitante, Usuária cadastrada, Moderadora e o Chatbot (IA) como sistema externo.
- **16 casos de uso**, como ler postagens, conversar com o chatbot, publicar e comentar.
- **Generalização:** a Usuária herda tudo da Visitante, e a Moderadora herda tudo da Usuária.
- **«include»:** conversar com o chatbot *sempre* inclui ver o aviso e receber a orientação.
- **«extend»:** o alerta de urgência só aparece *às vezes*, quando o sintoma é grave. Responder um comentário também é um extend de comentar.
- O chatbot está ligado à **Visitante**, porque não exige login.

### MER (Modelo Entidade-Relacionamento)

Com os casos de uso prontos, vimos quais informações o site precisava guardar. As coisas que apareciam nas ações (usuária, postagem, comentário, conversa, sintoma...) viraram **entidades**. Fizemos o modelo conceitual no estilo do brModelo e depois o modelo lógico.

- **9 entidades** no conceitual, cada uma com seus atributos e chave primária.
- **1:1:** cada conversa gera uma orientação.
- **1:N:** uma usuária publica várias postagens; uma postagem tem vários comentários.
- **N:N:** uma usuária curte várias postagens; um sintoma pode indicar várias doenças. No modelo lógico esses relacionamentos viraram tabelas novas (CURTIDA, CONVERSA_SINTOMA e SINTOMA_DOENCA).
- **Autorrelacionamento:** um comentário pode responder outro comentário.
- **CONVERSA não se liga a USUARIA:** como o chatbot não exige login, a conversa é identificada só pela sessão do navegador.

### Kanban

Usamos o Kanban no **Trello** para organizar o trabalho da dupla durante o semestre. O planejamento completo e os cards estão nos arquivos do Kanban, entregues à parte.

- **Colunas:** Backlog, A Fazer, Fazendo e Feito.
- **25 cards** divididos em 5 etapas (planejamento, modelagem, telas, desenvolvimento do protótipo e testes), mais 8 itens no Backlog (próxima versão e ideias).
- Cada card tem descrição, checklist, etiqueta, responsável e datas.
- No máximo 2 cards em "Fazendo" por pessoa, para não começar tudo e não terminar nada.
- Antes de ir para "Feito", o colega revisava a tarefa.

### Como os três se ligam

O **diagrama de casos de uso** mostrou o que o site faz. Daí saiu o **MER**, com os dados necessários para isso funcionar. Tudo virou card no **Kanban**, inclusive o próprio trabalho de fazer os diagramas (cards C07 a C10). E no código cada rota do site atende um caso de uso: por exemplo, `/chatbot` é o UC03 e `/chatbot/nova` é o UC07.

Um exemplo de como uma decisão passa pelos três: quando decidimos que o chatbot **não** exigiria login (card C11), ligamos o caso de uso do chatbot à Visitante, tiramos do MER a ligação entre CONVERSA e USUARIA e fizemos a tela do chatbot funcionar sem cadastro (card C17).
