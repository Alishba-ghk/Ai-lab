from lab6_search import Retriever, show_hits
records = [
    {'id': 'returns:damage', 'text': 'For a damaged parcel, contact support within 48 hours and attach photographs of the item and packaging.', 'region': 'PK'},
    {'id': 'returns:change', 'text': 'For a change of mind, return unused items within 14 days.', 'region': 'PK'},
    {'id': 'returns:damage:other', 'text': 'Damaged parcel reports in the other region have a 72 hour window.', 'region': 'OTHER'},
]
engine = Retriever(records)
show_hits(engine.search('damaged parcel photographs', k=1, filters={'region': 'PK'}))
