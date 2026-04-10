import requests

while True:
    choice = input('\nChoose a number from 1 to 83: ')
    if not choice.isdigit():
        print('Please enter a number')
        continue
    choice = int(choice)
    if choice > 83 or choice <1:
        print('I said 1 to 83')
        continue

    req_person = requests.get(f"https://swapi.py4e.com/api/people/{choice}/")
    person = req_person.json()
    homeworld_url = person['homeworld']
    planet_id = homeworld_url.rstrip('/').split('/')[-1]
    req_planet = requests.get(f"https://swapi.py4e.com/api/planets/{planet_id}")
    planet = req_planet.json() 

    print(f'\nName: {person['name']}')
    print(f'Gender: {person['gender']}')
    print(f'Birth year: {person['birth_year']}')
    print(f'Homeworld: {planet['name']}')

    print('\nFilms involved in: ')
    for film in person['films']:
        req = requests.get(film)
        film = req.json()
        print("Film name:", film['title'])

    keep_going = input('\nWould you like to keep going? y/n: ').lower()
    if keep_going != 'y':
        break
    else:
        continue