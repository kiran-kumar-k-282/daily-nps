import requests

# మీ టెలిగ్రామ్ బాట్ వివరాలు ఇక్కడ మార్చండి
TELEGRAM_BOT_TOKEN = '9184799578:AAHqe-kfxPcfN4y3qXV8fXW23qK2MO8AFwY'
CHAT_ID = '6115268506'

def get_nse_data():
    session = requests.Session()
    session.headers.update({
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/122.0.0.0 Safari/537.36'
        ),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en-US,en;q=0.9',
        'Referer': 'https://www.nseindia.com/market-data/bulk-deals',
    })

    # కుకీలు సెట్ చేయడానికి ముందుగా హోమ్ పేజీని విజిట్ చేయడం ముఖ్యం
    session.get('https://www.nseindia.com')

    url = 'https://www.nseindia.com/api/block-deals'

    try:
        response = session.get(url)
        if response.status_code == 200:
            return response.json()  # డేటా విజయవంతంగా వచ్చింది
        else:
            return (
                f'డేటా పొందడంలో సమస్య వచ్చింది. Status:'
                f' {response.status_code}'
            )
    except Exception as e:
        return f'లోపం జరిగింది: {e}'


def send_telegram_message(message):
    api_url = (
        f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    )
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
    }
    requests.post(api_url, data=payload)


def main():
    nse_data = get_nse_data()

    # డేటా డిక్షనరీ రూపంలో ఉంటే, సింపుల్ మెసేజ్‌గా మలచాలి లేదా పూర్తి సమాచారం పంపాలి
    if isinstance(nse_data, dict):
        # ఉదాహరణకు డేటా లోని కీలను ప్రింట్ చేయడం లేదా ఫిల్టర్ చేయడం
        message = (
            'NSE నుండి బల్క్ డీల్స్ డేటా విజయవంతంగా సేకరించబడింది.'
        )
    else:
        message = nse_data

    send_telegram_message(message)


if __name__ == '__main__':
    main()
