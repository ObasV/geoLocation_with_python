import requests

def get_ip_information(ip):
    url = f'http://ip-api.com/json/{ip}'.rstrip('/')

    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        data = r.json()
        if data['status'] != 'success':
            raise ValueError(data.get('message', 'API error'))
        return data
    except Exception as e:
        print(f'Error: {e}')
        return None

        
def show_info():
    ip = input('IP address (leave empty for your own): ').strip()
        
    info = get_ip_information(ip)
    if not info:
        print('Could not fetch info')
        return

    print('.'*50)
    print(f'''\nIP Geolocation - 
            {info.get('query', 'Your IP')}''')
    print('.'*50)
    print(f'Country: {info.get('country')} --- {info.get('countryCode')}')
    print(f'City: {info.get('city')}, {info.get('regionName')}')
    print(f'Lat / Lon: {info.get('lat')} / {info.get('lon')}')
    print(f'Timezone: {info.get('timezone')}')
    print(f'Status: {info.get('status')}')
    print('.'*50)



def main():
    while True:
        print('\nReal-time IP Geolocation')
        print('1. Check IP information')
        print('2. Exit')
        choice = input('Choose options(1 or 2):')
        if choice == '1':
            show_info()
        elif choice == "2":
            break
        
if __name__ == "__main__":
    main()


