from database import Neo4jConnection

RECOMMEND_BY_ARTIST = """
MATCH (u:User {user_id: $user_id})-[:LIKED]->(liked:Song)
MATCH (liked)-[:PERFORMED_BY]->(artist:Artist)<-[:PERFORMED_BY]-(candidate:Song)
WHERE NOT (u)-[:LISTENED_TO]->(candidate)
RETURN candidate.title AS musica,
       artist.name AS artista,
       count(*) AS pontuacao,
       candidate.popularity AS popularidade
ORDER BY pontuacao DESC, popularidade DESC
LIMIT $limit
"""

RECOMMEND_BY_GENRE = """
MATCH (u:User {user_id: $user_id})-[:LIKED]->(liked:Song)-[:BELONGS_TO_GENRE]->(genre:Genre)
MATCH (candidate:Song)-[:BELONGS_TO_GENRE]->(genre)
WHERE NOT (u)-[:LISTENED_TO]->(candidate)
RETURN candidate.title AS musica,
       genre.name AS genero,
       count(*) AS pontuacao,
       candidate.popularity AS popularidade
ORDER BY pontuacao DESC, popularidade DESC
LIMIT $limit
"""


def recommend_songs(connection, user_id, limit=5):
    artist_recommendations = connection.run(
        RECOMMEND_BY_ARTIST,
        {"user_id": user_id, "limit": limit},
    )

    genre_recommendations = connection.run(
        RECOMMEND_BY_GENRE,
        {"user_id": user_id, "limit": limit},
    )

    recommendations = {}

    for item in artist_recommendations:
        title = item["musica"]
        recommendations[title] = {
            "musica": title,
            "artista": item.get("artista"),
            "genero": None,
            "pontuacao": item["pontuacao"] * 2,
            "popularidade": item["popularidade"],
        }

    for item in genre_recommendations:
        title = item["musica"]
        if title not in recommendations:
            recommendations[title] = {
                "musica": title,
                "artista": None,
                "genero": item.get("genero"),
                "pontuacao": item["pontuacao"],
                "popularidade": item["popularidade"],
            }
        else:
            recommendations[title]["pontuacao"] += item["pontuacao"]

    return sorted(
        recommendations.values(),
        key=lambda item: (-item["pontuacao"], -item["popularidade"]),
    )[:limit]
