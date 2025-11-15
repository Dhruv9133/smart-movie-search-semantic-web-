from rdflib import Graph

# Load RDF graph
g = Graph()
g.parse("movies.ttl", format="ttl")

# 1. Query movies from a specific country
country = "India"
query_country = f"""
PREFIX schema: <http://schema.org/>
SELECT ?name ?genre ?date
WHERE {{
    ?movie a schema:Movie ;
           schema:countryOfOrigin "{country}" ;
           schema:name ?name ;
           schema:genre ?genre ;
           schema:datePublished ?date .
}}
"""

print(f"🎬 Movies from {country}:\n")
for row in g.query(query_country):
    print(f"- {row.name} ({row.genre}, {row.date})")

# 2. Query movies by a specific genre
genre = "Science Fiction"
query_genre = f"""
PREFIX schema: <http://schema.org/>
SELECT ?name ?country ?date
WHERE {{
    ?movie a schema:Movie ;
           schema:genre "{genre}" ;
           schema:name ?name ;
           schema:countryOfOrigin ?country ;
           schema:datePublished ?date .
}}
"""

print(f"\n🎭 Movies in {genre} genre:\n")
for row in g.query(query_genre):
    print(f"- {row.name} from {row.country} ({row.date})")
