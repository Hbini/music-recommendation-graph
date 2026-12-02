// Recomenda músicas com base em artistas em comum
MATCH (u:User {user_id: $user_id})-[:LIKED]->(liked:Song)
MATCH (liked)-[:PERFORMED_BY]->(artist:Artist)<-[:PERFORMED_BY]-(candidate:Song)
WHERE NOT (u)-[:LISTENED_TO]->(candidate)
RETURN candidate.title AS musica,
       artist.name AS artista,
       count(*) AS pontuacao
ORDER BY pontuacao DESC, candidate.popularity DESC
LIMIT 5;

// Recomenda músicas com base em gêneros em comum
MATCH (u:User {user_id: $user_id})-[:LIKED]->(liked:Song)-[:BELONGS_TO_GENRE]->(genre:Genre)
MATCH (candidate:Song)-[:BELONGS_TO_GENRE]->(genre)
WHERE NOT (u)-[:LISTENED_TO]->(candidate)
RETURN candidate.title AS musica,
       genre.name AS genero,
       count(*) AS pontuacao
ORDER BY pontuacao DESC, candidate.popularity DESC
LIMIT 5;
