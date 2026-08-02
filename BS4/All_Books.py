import re
import requests 
from bs4 import BeautifulSoup


url = 'https://books.toscrape.com/'

ans = []

while url:
    results = requests.get(url)
    results.raise_for_status()
    results.encoding = "utf-8"
    soup = BeautifulSoup(results.text,'html.parser')
    book_details = soup.find_all('article', attrs={'class' : 'product_pod'})
    for book_detail in book_details:
        book_name = book_detail.find_all('a')[1]['title']
        book_url = url.split('page')[0] + book_detail.find_all('a')[1]['href']
        book_price = book_detail.find('p', attrs = {'class' : 'price_color'}).get_text(strip=True)
        book_rating = book_detail.find('p', attrs = {'class' : lambda x : x.startswith('star-rating')})['class'][1]
        book_availability = book_detail.find('p', attrs = {'class' : 'instock availability'}).get_text(strip=True)

        mp = {"title": book_name,
                "price": book_price,
                "availability": book_availability,
                "rating": book_rating,
                "book_url": book_url}
        ans.append(mp)
    page_navigation = soup.find('ul', attrs={'class' : 'pager'})

    url_tag = page_navigation.find('li', attrs={'class' : 'next'})
    if url_tag is not None:
        url = url.split('page')[0] + url_tag.find('a')['href']
    else: 
        break
    print(url)

print(len(ans))

print(ans)
