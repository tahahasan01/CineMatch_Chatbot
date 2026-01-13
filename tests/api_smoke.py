import requests
base='http://127.0.0.1:5000'
print('health', requests.get(base+'/api/health').status_code)
tr = requests.get(base+'/api/trending')
print('trending status', tr.status_code)
movies = tr.json().get('movies', [])
print('trending count', len(movies))
if movies:
    m = movies[0]
    mid = m.get('id') or m.get('movie_id')
    print('sample movie id', mid)
    s = requests.get(base+'/api/search', params={'query':'space adventure','user_id':1})
    print('/api/search status', s.status_code, 'results', len(s.json().get('movies', [])))
    lk = requests.post(base+f'/api/movie/{mid}/like', json={'user_id':1})
    print('like status', lk.status_code, lk.json())
    w = requests.post(base+f'/api/movie/{mid}/watch', json={'user_id':1})
    print('watch status', w.status_code, w.json())
    rec = requests.get(base+f'/api/recommendations/1')
    print('recommendations status', rec.status_code, 'count', rec.json().get('count'))
else:
    print('no trending movies')
