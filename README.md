# Recomendação de Músicas com Grafos

Projeto desenvolvido para criar um algoritmo de recomendação de músicas utilizando grafos no Neo4j.

## Descrição

O sistema modela usuários, músicas, artistas e gêneros musicais como nós de um grafo. As interações entre usuários e músicas, bem como as relações entre músicas, artistas e gêneros, são representadas como relacionamentos.

A recomendação considera:

- Gêneros preferidos pelo usuário
- Artistas já ouvidos ou curtidos
- Músicas curtidas por usuários com gostos semelhantes
- Popularidade como critério de desempate

## Tecnologias

- Python 3.10+
- Neo4j
- Biblioteca `neo4j`
- Variáveis de ambiente com `python-dotenv`

## Estrutura

```text
music-recommendation-graph/
├── README.md
├── requirements.txt
├── .env.example
├── queries/
│   └── recommendations.cypher
└── src/
    ├── main.py
    ├── database.py
    ├── seed.py
    └── recommender.py
```

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Crie um arquivo `.env` com base no `.env.example`:

```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=sua_senha
```

3. Execute o projeto:

```bash
python src/main.py
```

O script cria a base de dados de exemplo, executa o algoritmo de recomendação e exibe as músicas sugeridas para cada usuário.

## Modelagem do grafo

| Nó | Propriedades | Relações |
|---|---|---|
| User | name, user_id | LISTENED_TO, LIKED |
| Song | title, song_id, popularity | PERFORMED_BY, BELONGS_TO_GENRE |
| Artist | name, artist_id | HAS_GENRE |
| Genre | name | — |

## Consulta principal

A consulta de recomendação busca músicas que compartilham gênero ou artista com músicas já curtidas pelo usuário, priorizando itens ainda não ouvidos.

```cypher
MATCH (u:User {user_id: $user_id})-[:LIKED]->(liked:Song)
MATCH (liked)-[:PERFORMED_BY]->(a:Artist)<-[:PERFORMED_BY]-(candidate:Song)
WHERE NOT (u)-[:LISTENED_TO]->(candidate)
RETURN candidate.title AS musica,
       a.name AS artista,
       count(*) AS score
ORDER BY score DESC, candidate.popularity DESC
LIMIT 5
```

## Resultado esperado

Para cada usuário, o sistema retorna até cinco músicas recomendadas, ordenadas pela pontuação de similaridade e popularidade.
