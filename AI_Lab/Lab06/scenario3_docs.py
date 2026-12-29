from lab6_search import Retriever, show_hits
records = [
    {'id': 'auth:v2', 'text': 'Renew an expired API token with POST /v2/token/refresh. Send the refresh_token field; never print its value in logs.', 'version': 'v2'},
    {'id': 'auth:v1', 'text': 'Renew an expired API token with POST /v1/auth/renew.', 'version': 'v1'},
]
engine = Retriever(records)
show_hits(engine.search('renew expired API token', k=1, filters={'version': 'v2'}))
