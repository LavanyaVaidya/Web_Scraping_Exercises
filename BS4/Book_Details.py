import requests 
from bs4 import BeautifulSoup


url = 'https://books.toscrape.com/'
ans = []
text_to_category_map = {   
    'UPC' : 'upc',
    'Product Type' : 'product_type',
    'Price (excl. tax)' : 'price_excl_tax',
    'Price (incl. tax)' : 'price_incl_tax',
    'Tax' :	'tax',
    'Availability': 'availability',
    'Number of reviews' : 'reviews'
}
mp = {}

while url:
    results = requests.get(url)
    results.raise_for_status()
    results.encoding = "utf-8"
    soup = BeautifulSoup(results.text,'html.parser')
    book_details = soup.find_all('article', attrs={'class' : 'product_pod'})
    for book_detail in book_details:
        book_name = book_detail.find_all('a')[1]['title']
        book_url = url.split('page')[0] + book_detail.find_all('a')[1]['href']

        book_detail_page = requests.get(book_url)
        book_detail_page.encoding = "utf-8"
        book_soup = BeautifulSoup(book_detail_page.text,'html.parser')

        book_details_table = book_soup.find('table')

        for rows in book_details_table.find_all('tr'):
                print(rows)
                mp[text_to_category_map[rows.find_all('th')[0].get_text(strip=True)]] = rows.find_all('td')[0].get_text(strip=True)

        mp["title"] = book_name
        ans.append(mp)
    page_navigation = soup.find('ul', attrs={'class' : 'pager'})

    url_tag = page_navigation.find('li', attrs={'class' : 'next'})
    if url_tag is not None:
        url = url.split('page')[0] + url_tag.find('a')['href']
    else: 
        break
    print(url)
    break

print(len(ans))

print(ans)
