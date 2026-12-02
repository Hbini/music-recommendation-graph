from database import Neo4jConnection

CREATE_GRAPH = """
MERGE (u1:User {user_id: 'u1'}) SET u1.name = 'Ana'
MERGE (u2:User {user_id: 'u2'}) SET u2.name = 'Bruno'
MERGE (u3:User {user_id: 'u3'}) SET u3.name = 'Carla'

MERGE (g1:Genre {name: 'Rock'})
MERGE (g2:Genre {name: 'Pop'})
MERGE (g3:Genre {name: 'MPB'})

MERGE (a1:Artist {artist_id: 'a1'}) SET a1.name = 'Queen'
MERGE (a2:Artist {artist_id: 'a2'}) SET a2.name = 'The Beatles'
MERGE (a3:Artist {artist_id: 'a3'}) SET a3.name = 'Taylor Swift'
MERGE (a4:Artist {artist_id: 'a4'}) SET a4.name = 'Caetano Veloso'

MERGE (s1:Song {song_id: 's1'}) SET s1.title = 'Bohemian Rhapsody', s1.popularity = 95
MERGE (s2:Song {song_id: 's2'}) SET s2.title = 'We Will Rock You', s2.popularity = 90
MERGE (s3:Song {song_id: 's3'}) SET s3.title = 'Hey Jude', s3.popularity = 92
MERGE (s4:Song {song_id: 's4'}) SET s4.title = 'Let It Be', s4.popularity = 94
MERGE (s5:Song {song_id: 's5'}) SET s5.title = 'Love Story', s5.popularity = 96
MERGE (s6:Song {song_id: 's6'}) SET s6.title = 'Alegria, Alegria', s6.popularity = 85

MERGE (a1)-[:HAS_GENRE]->(g1)
MERGE (a2)-[:HAS_GENRE]->(g1)
MERGE (a3)-[:HAS_GENRE]->(g2)
MERGE (a4)-[:HAS_GENRE]->(g3)

MERGE (s1)-[:PERFORMED_BY]->(a1)
MERGE (s2)-[:PERFORMED_BY]->(a1)
MERGE (s3)-[:PERFORMED_BY]->(a2)
MERGE (s4)-[:PERFORMED_BY]->(a2)
MERGE (s5)-[:PERFORMED_BY]->(a3)
MERGE (s6)-[:PERFORMED_BY]->(a4)

MERGE (s1)-[:BELONGS_TO_GENRE]->(g1)
MERGE (s2)-[:BELONGS_TO_GENRE]->(g1)
MERGE (s3)-[:BELONGS_TO_GENRE]->(g1)
MERGE (s4)-[:BELONGS_TO_GENRE]->(g1)
MERGE (s5)-[:BELONGS_TO_GENRE]->(g2)
MERGE (s6)-[:BELONGS_TO_GENRE]->(g3)

MERGE (u1)-[:LISTENED_TO]->(s1)
MERGE (u1)-[:LIKED]->(s1)
MERGE (u1)-[:LISTENED_TO]->(s3)
MERGE (u1)-[:LIKED]->(s3)

MERGE (u2)-[:LISTENED_TO]->(s2)
MERGE (u2)-[:LIKED]->(s2)
MERGE (u2)-[:LISTENED_TO]->(s4)
MERGE (u2)-[:LIKED]->(s4)

MERGE (u3)-[:LISTENED_TO]->(s5)
MERGE (u3)-[:LIKED]->(s5)
MERGE (u3)-[:LISTENED_TO]->(s6)
MERGE (u3)-[:LIKED]->(s6)
"""


def create_sample_graph(connection):
    connection.run(CREATE_GRAPH)
    print("Base de dados de exemplo criada com sucesso.")
