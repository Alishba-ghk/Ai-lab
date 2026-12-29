from lab6_search import Retriever, show_hits
records = [
    {'id': 'remote:staff', 'text': 'Employees may request remote work with manager approval.', 'audience': 'employee'},
    {'id': 'remote:contractor', 'text': 'Contractors may work remotely only when the signed contract explicitly permits remote work.', 'audience': 'contractor'},
]
engine = Retriever(records)
show_hits(engine.search('remote work', k=1, filters={'audience': 'contractor'}))
