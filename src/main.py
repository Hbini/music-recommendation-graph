from database import Neo4jConnection
from recommender import recommend_songs
from seed import create_sample_graph


def main():
    connection = Neo4jConnection()

    try:
        create_sample_graph(connection)

        users = connection.run(
            "MATCH (u:User) RETURN u.user_id AS user_id, u.name AS name ORDER BY u.user_id"
        )

        for user in users:
            recommendations = recommend_songs(connection, user["user_id"])

            print(f"\nRecomendações para {user['name']}:")

            if not recommendations:
                print("Nenhuma recomendação encontrada.")
                continue

            for index, song in enumerate(recommendations, start=1):
                artist = song.get("artista") or "Artista não identificado"
                genre = song.get("genero") or "Gênero não identificado"

                print(
                    f"{index}. {song['musica']} — {artist} "
                    f"| Gênero: {genre} | Pontuação: {song['pontuacao']}"
                )
    finally:
        connection.close()


if __name__ == "__main__":
    main()
